-- Demo accounts: the password of each user is <username>123, e.g. alice123.
-- Hashes are in Werkzeug format; verify with werkzeug.security.check_password_hash.
INSERT INTO "User" (id, username, password) VALUES
    (1, 'alice', 'scrypt:32768:8:1$ws3UW4ppe4Un6YRs$74f0a6bd5fe86d9f138bfa48404f4e483b4d121caa1bb1f7867299d3f26e97df6e26e624dd9e76e740f20490e3a95254af16d2fa89a50d51dcc92fbda153fb12'),
    (2, 'bob', 'scrypt:32768:8:1$38jPMFUoAQfrhfsN$b46ff03926b7f49235ff950fd7db91fc1894bce1179dddfecde5317408eac732d5d9bc2b023fa34c9463beac803521c5c721fb72ee901884558df104cdef06fd'),
    (3, 'carol', 'scrypt:32768:8:1$GYq8LRG9RpLFfT8J$db826b7a3856755c6685d0136fe4c09f40434c62bc8f4ec6ab20f59b6dfe9604c10752fc3d6fcacf79ed4015c7795b2c130a3bf7bd3d3f784ef64a2113268ee1'),
    (4, 'dave', 'scrypt:32768:8:1$fvuneSMtp0kpWZCJ$ebc54c433907ef708deeb2f0eda58fdb92236a861aec882762323c5ceb9cf6800de7872321667ef9d4b2714350b0b05286d768c0c2af49e8142177f982e3bcfe'),
    (5, 'eve', 'scrypt:32768:8:1$mhQhbtTn3soJuQRw$2184716727ab012d79bfa87dba66198f3527e385f6fa34067515e105cc6e2e6eb3593ca7c08b9099e11a4e14415455e196ea0257cc7d4e8bf84aaabff8020af1');

INSERT INTO "Message" (text, user_id) VALUES
    ('Hello everyone, Alice here!', 1),
    ('Bob checking in.', 2),
    ('Nice to meet you all.', 3),
    ('Is this thing on?', 4),
    ('Just listening in.', 5);
