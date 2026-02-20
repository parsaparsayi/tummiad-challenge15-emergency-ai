def generate_message(situation, emotion):
    """
    Generate emergency instruction
    based on situation AND emotion.
    """

    # If panic or fear detected
    if emotion in ["fear", "sadness", "anger"]:
        calming_prefix = "Take a deep breath. Stay as calm as possible. "
    else:
        calming_prefix = ""

    if situation == "trapped":
        return calming_prefix + "Avoid unnecessary movement. Conserve your energy."

    elif situation == "bleeding":
        return calming_prefix + "Apply firm pressure to the wound to reduce bleeding."

    elif situation == "fire":
        return calming_prefix + "Stay low. Cover your mouth and move away from smoke."

    elif situation == "distress":
        return calming_prefix + "Try to make noise periodically so rescuers can find you."

    else:
        return calming_prefix + "Emergency services are trying to locate you."
