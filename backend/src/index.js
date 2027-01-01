const MAX_BODY_BYTES = 1100000;
const MAX_FILE_BYTES = 1024 * 1024;
const ALLOWED_TYPES = new Set(["image/png", "image/jpeg", "image/gif", "image/webp", "application/pdf"]);

function response(body, status, origin, headers = {}) {
  return new Response(body, {status, headers:{"Access-Control-Allow-Origin":origin,"Access-Control-Allow-Methods":"GET, POST, OPTIONS","Access-Control-Allow-Headers":"Authorization, Content-Type","Access-Control-Max-Age":"86400","Vary":"Origin",...headers}});
}
function json(data, status, origin) {
  return response(JSON.stringify(data), status, origin, {"Content-Type":"application/json; charset=utf-8","Cache-Control":"no-store"});
}
function safeFileName(name) {
  return (name || "example").replace(/[\\/\r\n"\x00-\x1f]/g, "_").slice(0, 120) || "example";
}
function authorized(request, env) {
  const value = request.headers.get("Authorization") || "";
  return Boolean(env.ADMIN_TOKEN) && value === "Bearer " + env.ADMIN_TOKEN;
}
export default {
  async fetch(request, env) {
    const origin = request.headers.get("Origin") || "";
    const allowedOrigin = env.ALLOWED_ORIGIN;
    if (origin !== allowedOrigin) return new Response("Forbidden", {status:403});
    if (request.method === "OPTIONS") return response(null, 204, allowedOrigin);
    const url = new URL(request.url);
    if (url.pathname === "/api/requests" && request.method === "POST") {
      const length = Number(request.headers.get("Content-Length") || 0);
      if (length > MAX_BODY_BYTES) return json({error:"Request is too large."}, 413, allowedOrigin);
      let form;
      try { form = await request.formData(); } catch { return json({error:"Invalid form data."}, 400, allowedOrigin); }
      const idea = String(form.get("idea") || "").trim();
      const category = String(form.get("category") || "").trim();
      const useCase = String(form.get("useCase") || "").trim();
      const details = String(form.get("details") || "").trim();
      if (!idea || idea.length > 100 || !category || category.length > 80 || !useCase || useCase.length > 120 || details.length > 1200) {
        return json({error:"Check the required fields and their length."}, 400, allowedOrigin);
      }
      const candidate = form.get("attachment");
      let fileName = null, fileType = null, fileBytes = null;
      if (candidate && typeof candidate === "object" && "arrayBuffer" in candidate && candidate.size > 0) {
        fileType = candidate.type;
        if (candidate.size > MAX_FILE_BYTES) return json({error:"The example file must be 1 MB or smaller."}, 413, allowedOrigin);
        if (!ALLOWED_TYPES.has(fileType)) return json({error:"Use a PNG, JPG, GIF, WebP or PDF example file."}, 415, allowedOrigin);
        fileName = safeFileName(candidate.name);
        fileBytes = new Uint8Array(await candidate.arrayBuffer());
      }
      const id = crypto.randomUUID();
      const createdAt = new Date().toISOString();
      try {
        await env.DB.prepare("INSERT INTO emoji_requests (id, created_at, idea, category, use_case, details, attachment_name, attachment_type, attachment) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)")
          .bind(id, createdAt, idea, category, useCase, details, fileName, fileType, fileBytes).run();
      } catch {
        return json({error:"The request could not be saved. Please try again later."}, 503, allowedOrigin);
      }
      return json({ok:true}, 201, allowedOrigin);
    }
    if (!url.pathname.startsWith("/api/requests")) return json({error:"Not found."}, 404, allowedOrigin);
    if (!authorized(request, env)) return json({error:"Invalid admin key."}, 401, allowedOrigin);
    if (url.pathname === "/api/requests" && request.method === "GET") {
      const result = await env.DB.prepare("SELECT id, created_at, idea, category, use_case, details, attachment_name, attachment_type FROM emoji_requests ORDER BY created_at DESC LIMIT 500").all();
      const requests = (result.results || []).map(row => ({id:row.id, createdAt:row.created_at, idea:row.idea, category:row.category, useCase:row.use_case, details:row.details, attachment:row.attachment_name ? {name:row.attachment_name,type:row.attachment_type} : null}));
      return json({requests}, 200, allowedOrigin);
    }
    const match = url.pathname.match(/^\/api\/requests\/([0-9a-f-]+)\/attachment$/i);
    if (match && request.method === "GET") {
      const row = await env.DB.prepare("SELECT attachment_name, attachment_type, attachment FROM emoji_requests WHERE id = ?").bind(match[1]).first();
      if (!row || !row.attachment) return json({error:"Attachment not found."}, 404, allowedOrigin);
      return response(row.attachment, 200, allowedOrigin, {"Content-Type":"application/octet-stream","Content-Disposition":'attachment; filename="' + safeFileName(row.attachment_name) + '"',"Cache-Control":"no-store","X-Content-Type-Options":"nosniff"});
    }
    return json({error:"Not found."}, 404, allowedOrigin);
  }
};
