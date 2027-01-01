CREATE TABLE IF NOT EXISTS emoji_requests (
  id TEXT PRIMARY KEY NOT NULL,
  created_at TEXT NOT NULL,
  idea TEXT NOT NULL,
  category TEXT NOT NULL,
  use_case TEXT NOT NULL,
  details TEXT NOT NULL DEFAULT '',
  attachment_name TEXT,
  attachment_type TEXT,
  attachment BLOB
);
CREATE INDEX IF NOT EXISTS emoji_requests_created_at ON emoji_requests(created_at DESC);
