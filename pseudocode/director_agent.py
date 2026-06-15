from statistics import mean


class DirectorAgent:

    def evaluate(self, state):

        if self.is_stuck(state):
            return (
                "User appears stuck. "
                "Provide a subtle hint."
            )

        return None

    def is_stuck(self, state):

        if len(state.conversation) < 3:
            return False

        return (
            state.deliverables == {}
        )