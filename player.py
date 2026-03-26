from dataclasses import dataclass, field

@dataclass
class Player:
    role: str
    skill: int = 1
    reputation: int = 0
    system_integrity: int = 100
    score: int = 0
    victory_flag: bool = False
    history: list = field(default_factory=list)

    def apply_delta(self, skill=0, reputation=0, integrity=0, score=0):
        self.skill = max(0, self.skill + skill)
        self.reputation = max(-100, self.reputation + reputation)
        self.system_integrity = max(0, min(100, self.system_integrity + integrity))
        self.score = max(0, self.score + score)

    def snapshot(self):
        return {
            "role": self.role,
            "skill": self.skill,
            "reputation": self.reputation,
            "system_integrity": self.system_integrity,
            "score": self.score,
            "victory_flag": self.victory_flag
        }