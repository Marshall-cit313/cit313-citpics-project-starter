-- CITPics database (SQLite). Run Run > Reset Database in Codio (or: flask --app app init-db)
-- to create it. That DELETES the old database and starts fresh from this file.
-- Add your customer's tables and columns at the bottom (and document them in your README).

DROP TABLE IF EXISTS comment;
DROP TABLE IF EXISTS pic;
DROP TABLE IF EXISTS user;

CREATE TABLE user (
  u_ID       INTEGER PRIMARY KEY AUTOINCREMENT,
  u_FName    VARCHAR(100) NOT NULL,
  u_LName    VARCHAR(100) NOT NULL,
  u_Email    VARCHAR(100) NOT NULL UNIQUE,
  u_Password VARCHAR(255) NOT NULL,          -- generate_password_hash(), never MD5 or plain text
  u_Location VARCHAR(5),                     -- ZIP code
  u_isAdmin  BOOLEAN NOT NULL DEFAULT 0
);

CREATE TABLE pic (
  p_ID       INTEGER PRIMARY KEY AUTOINCREMENT,
  p_Filename VARCHAR(100) NOT NULL,          -- the unique name you saved in static/uploads/
  p_Title    VARCHAR(128) NOT NULL,
  p_Summary  TEXT,
  p_Upload   TIMESTAMP DEFAULT CURRENT_TIMESTAMP,   -- UTC
  p_Likes    INTEGER NOT NULL DEFAULT 0,
  u_ID       INTEGER NOT NULL,
  FOREIGN KEY (u_ID) REFERENCES user(u_ID) ON DELETE CASCADE
);

CREATE TABLE comment (
  c_ID   INTEGER PRIMARY KEY AUTOINCREMENT,
  c_Text TEXT NOT NULL,
  c_Date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,       -- UTC
  p_ID   INTEGER NOT NULL,
  u_ID   INTEGER NOT NULL,                   -- who wrote the comment
  FOREIGN KEY (p_ID) REFERENCES pic(p_ID) ON DELETE CASCADE,
  FOREIGN KEY (u_ID) REFERENCES user(u_ID) ON DELETE CASCADE
);

-- Admin account. Email admin@citpics.com, password adminofPics
-- (the long string is the werkzeug generate_password_hash() of the password).
INSERT INTO user (u_FName, u_LName, u_Email, u_Password, u_Location, u_isAdmin)
VALUES ('Site', 'Admin', 'admin@citpics.com', 'scrypt:32768:8:1$JfXhboV2yndAqO4v$0bc14793c83f37adf33112335b6cea11f77a638fcb083df7444c3287e2190a4eef47e1798574c19050f1499ad7350c36f5ff1d32f38e81949621b08cd1e07578', '25755', 1);

-- Your customer's tables go here.
