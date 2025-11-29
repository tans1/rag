from .study_mode.explanation_prompt import get_explanation_prompt



def get_prompt(mode:str) -> str:
    match mode:
        case "explanation":
            return get_explanation_prompt()
        case _:
            pass