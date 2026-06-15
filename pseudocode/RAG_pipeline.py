class RAGPipeline:

    def retrieve(
        self,
        query,
        simulation_id,
        top_k=5
    ):

        chunks = self.vector_search(
            query,
            simulation_id,
            top_k
        )

        return chunks

    def vector_search(
        self,
        query,
        simulation_id,
        top_k
    ):

        return [
            {
                "source":
                "competency_framework.pdf",
                "content":
                "Vision, Trust, Entrepreneurship, Passion"
            }
        ]