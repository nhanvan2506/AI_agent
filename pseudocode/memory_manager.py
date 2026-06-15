class MemoryManager:

    def load_memory(
        self,
        user_id
    ):
        return {
            "rapport_score": 5,
            "memory_tags": {}
        }

    def save_memory(
        self,
        user_id,
        state
    ):
        pass

    def update_rapport(
        self,
        state,
        delta
    ):

        state.rapport_score = max(
            0,
            min(
                10,
                state.rapport_score + delta
            )
        )

        return state