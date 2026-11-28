import random
import string
import logging
import json
from datetime import datetime

logger = logging.getLogger()
logger.setLevel(logging.INFO)

def generate_code():
    """Generate a random 6-digit verification code"""
    return ''.join(random.choices(string.digits, k=6))

def lambda_handler(event,context):
    """
    Creates a custom authentication challenge.
    """
    logger.info("Triggers received: %s", json.dumps(event))

    try:
        if event['triggerSource'] == 'CreateAuthChallenge_Authentication':
            # Generate a verification code
            challenge_code = generate_code()

            # Get username for logging
            username = event['request']['userAttributes'].get('email', 'unknown user')

            # Create the challenge
            event['response'] = {
                'publicChallengeParameters': {
                    'message': 'Please enter the following code: ' + challenge_code
                },
                'privateChallengeParameters': {
                    'answer': challenge_code,
                    'timestamp': str(datetime.utcnow())
                }
            }

            logger.info(f"Created challenge for user: {username}")
            logger.info(f"Challenge code (remove in production): {challenge_code}")

        return event

    except Exception as e:
        logger.error(f"Error in CreateAuthChallenge: {str(e)}")
        raise e
