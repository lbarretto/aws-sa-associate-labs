import logging
import json

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def lambda_handler(event,context):
    """
    Verifies the response to the custom authentication challenge.
    """
    try:
        logger.info("VerifyAuthChallenge event: %s", json.dumps(event))

        if event['triggerSource'] == 'VerifyAuthChallengeResponse_Authentication':
            # Get the challenge answer provided by the user
            challenge_answer = event['request'].get('challengeAnswer', '')

            # Get the expected answer from private parameters
            expected_answer = event['request']['privateChallengeParameters'].get('answer', '')

            # Simple verification - just check if answers match
            is_correct = challenge_answer == expected_answer

            event['response'] = {
                'answerCorrect': is_correct
            }

            logger.info(f"Challenge verification result: {is_correct}")
            if not is_correct:
                logger.info("Invalid answer provided")

        return event

    except Exception as e:
        logger.error(f"Error in VerifyAuthChallenge: {str(e)}")
        raise e
