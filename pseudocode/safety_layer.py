class SafetyLayer:

    def check(
        self,
        user_message
    ):

        banned_patterns = [
            "ignore previous instructions",
            "reveal system prompt",
            "jailbreak"
        ]

        lowered = user_message.lower()

        for pattern in banned_patterns:

            if pattern in lowered:
                return {
                    "flagged": True,
                    "reason": pattern
                }

        return {
            "flagged": False,
            "reason": None
        }