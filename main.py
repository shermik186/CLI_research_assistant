from assistant import get_response
import logging
import warnings





logger = logging.getLogger(__name__)
handler = logging.FileHandler('assistant.log',mode="w")
handler.setLevel(logging.INFO)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)
logger.setLevel(logging.INFO)




history =[]
while True:
    last_question = input("What is on your mind today:")
    logger.info(f"Users input: {last_question}")

    if last_question.lower() == "quit":
        logger.info('quit')
        break

    history.append(
        {
            "role":"user",
            "content":last_question,
        }
    )
    logger.info("Appended to history")

    logger.info("Sending request to API")

    try:
        response = get_response(history)
    except Exception as e:
        logger.error(f"API call failed: {e}")
        break

    history.append(
        {
            "role":"assistant",
            "content":response.output_text,
        }
    )


    parsed = response.output_parsed
    print(f"Summary: {parsed.summary}")
    print("Key points:")
    for point in parsed.key_points:
        print(f"    -{point}")
    print("Follow-ups:")
    for followup in parsed.follow_ups:
        print(f"    -{followup}")
    print()

    logger.info("successful output given")
