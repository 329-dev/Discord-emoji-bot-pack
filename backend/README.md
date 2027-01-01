# Private emoji requests backend

The catalog stays on GitHub Pages. This Cloudflare Worker receives requests and stores them in a private D1 database. The public form can create requests; listing and downloading attachments require the Worker secret `ADMIN_TOKEN`. The secret is entered on `requests.html` and is held in page memory only until the page is refreshed or locked.

## Setup

1. Create a Cloudflare D1 database named `discord-emoji-requests` in the Cloudflare dashboard.
2. Replace `database_id` in `wrangler.toml` with the database ID from the dashboard.
3. From the repository root, apply the schema to the remote database: `npx wrangler d1 execute discord-emoji-requests --remote --file=backend/schema.sql`.
4. From the `backend` directory, set a long random admin key as a Worker secret: `npx wrangler secret put ADMIN_TOKEN`.
5. Deploy from the `backend` directory with `npx wrangler deploy`.
6. Set `window.REQUESTS_API` in `website/requests-config.js` to the deployed Worker URL.
7. Deploy the site and Worker. The expected site origin is configured as `ALLOWED_ORIGIN`; keep it restricted to the GitHub Pages origin.

The request page accepts PNG, JPG, GIF, WebP or PDF examples up to 1 MB. The backend validates size and content type and never returns request data without the admin key.

## Review page

Open `https://329-dev.github.io/Discord-emoji-bot-pack/requests.html` and enter the admin key. Use **Lock requests** when finished. The key is not written to website files or persistent browser storage.

## Operational notes

The admin key must only be stored as the Worker secret, never in the website files. The public intake endpoint is intended for ordinary requests; before a large public launch, enable Cloudflare rate limiting or Turnstile to reduce spam. D1 stores the uploaded example in the same private database row as the request. Delete requests and attached files from the D1 database after they are no longer needed; the review page does not currently have a delete action.
