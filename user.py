import hashlib


class User:
    def __init__(self, username, password, password_hash=None, scores=None):
        if not isinstance(username, str) or not username.strip():
            raise ValueError("Username cannot be empty")
        self.username = username.strip()
        self.password_hash = password_hash or hashlib.sha256(
            password.encode("utf-8")
        ).hexdigest()
        self.scores = scores if scores is not None else {}

    def verify_password(self, password):
        candidate = hashlib.sha256(password.encode("utf-8")).hexdigest()
        return candidate == self.password_hash

    def add_score(self, quiz_title, score):
        self.scores[quiz_title] = score

    def to_dict(self):
        return {
            "username": self.username,
            "password_hash": self.password_hash,
            "scores": self.scores,
        }

    @classmethod
    def from_dict(cls, data):
        return cls(
            username=data["username"],
            password="",
            password_hash=data["password_hash"],
            scores=data.get("scores", {}),
        )
