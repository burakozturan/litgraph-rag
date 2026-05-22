from openai import OpenAI

client = OpenAI()

def planner(state):
    prompt = f"""Plan literature review strategy:\n{state['query']}"""
    res = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return {"plan": res.choices[0].message.content}


def retriever(state):
    # placeholder (replace with vector DB / your paper corpus)
    chunks = [
        "Information diffusion models explain how ideas spread in networks.",
        "Threshold models describe adoption behavior under peer influence.",
        "Cascade dynamics depend heavily on network structure."
    ]
    return {"chunks": chunks}


def synthesizer(state):
    context = "\n".join(state["chunks"])

    prompt = f"""Write literature synthesis:\n\nCONTEXT:\n{context}\n\nQUESTION:\n{state['query']}\n\nPLAN:\n{state['plan']}"""

    res = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return {"draft": res.choices[0].message.content}


def critic(state):
    prompt = f"""Critique literature review:\n{state['draft']}"""

    res = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return {"critique": res.choices[0].message.content}


def finalizer(state):
    prompt = f"""Improve literature review:\nDRAFT:\n{state['draft']}\n\nCRITIQUE:\n{state['critique']}"""

    res = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    return {"final": res.choices[0].message.content}
