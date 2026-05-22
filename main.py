from graph import app

if __name__ == "__main__":
    result = app.invoke({
        "query": "How does information diffusion work in social networks?",
        "plan": "",
        "chunks": [],
        "draft": "",
        "critique": "",
        "final": ""
    })

    print("\nFINAL RESULT:\n")
    print(result["final"])
