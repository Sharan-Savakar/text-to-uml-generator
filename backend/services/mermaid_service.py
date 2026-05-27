def json_to_mermaid(data):

    diagram_type = data["diagram_type"]

    if diagram_type == "component":
        return component_json_to_mermaid(data)

    elif diagram_type == "class":
        return class_json_to_mermaid(data)

    elif diagram_type == "sequence":
        return sequence_json_to_mermaid(data)

    elif diagram_type == "activity":
        return activity_json_to_mermaid(data)

    elif diagram_type == "state":
        return state_json_to_mermaid(data)

    elif diagram_type == "usecase":
        return usecase_json_to_mermaid(data)

    elif diagram_type == "deployment":
        return deployment_json_to_mermaid(data)

    elif diagram_type == "package":
        return package_json_to_mermaid(data)

    else:
        raise ValueError(
            f"Unsupported diagram type: {diagram_type}"
        )


def component_json_to_mermaid(data):

    mermaid = "graph TD\n"

    for component in data["components"]:
        mermaid += (
            f'    {component["id"]}["{component["name"]}"]\n'
        )

    if "relationships" in data:
        for rel in data["relationships"]:
            mermaid += (
                f'    {rel["from"]} --> {rel["to"]}\n'
            )

    return mermaid

def class_json_to_mermaid(data):

    mermaid = "classDiagram\n"

    for cls in data["classes"]:
        mermaid += f'class {cls["name"]}\n'

    if "relationships" in data:
        for rel in data["relationships"]:
            mermaid += (
                f'{rel["from"]} --> {rel["to"]}\n'
            )

    return mermaid

def sequence_json_to_mermaid(data):

    mermaid = "sequenceDiagram\n"

    for participant in data["participants"]:
        mermaid += f'participant {participant["name"]}\n'

    for msg in data["messages"]:
        mermaid += (
            f'{msg["from"]}->>{msg["to"]}: {msg["message"]}\n'
        )

    return mermaid


def activity_json_to_mermaid(data):

    mermaid = "flowchart TD\n"

    for t in data["transitions"]:
        mermaid += (
            f'{t["from"]} --> {t["to"]}\n'
        )

    return mermaid


def state_json_to_mermaid(data):

    mermaid = "stateDiagram-v2\n"

    for t in data["transitions"]:
        mermaid += (
            f'{t["from"]} --> {t["to"]}\n'
        )

    return mermaid


def usecase_json_to_mermaid(data):

    mermaid = "graph LR\n"

    for actor in data["actors"]:
        mermaid += (
            f'{actor["name"]}[{actor["name"]}]\n'
        )

    for usecase in data["use_cases"]:
        mermaid += (
            f'{usecase["name"]}(("{usecase["name"]}"))\n'
        )

    for rel in data["relationships"]:
        mermaid += (
            f'{rel["from"]} --> {rel["to"]}\n'
        )

    return mermaid


def deployment_json_to_mermaid(data):

    mermaid = "graph TD\n"

    for node in data["nodes"]:
        mermaid += (
            f'{node["name"]}[{node["name"]}]\n'
        )

    for rel in data["relationships"]:
        mermaid += (
            f'{rel["from"]} --> {rel["to"]}\n'
        )

    return mermaid


def package_json_to_mermaid(data):

    mermaid = "graph TD\n"

    for pkg in data["packages"]:
        mermaid += (
            f'{pkg["name"]}[{pkg["name"]}]\n'
        )

    for rel in data["relationships"]:
        mermaid += (
            f'{rel["from"]} --> {rel["to"]}\n'
        )

    return mermaid