def lambda_handler(event,context):
    """
    Determines the next challenge in the authentication flow.
    """
    try:
        # Log the incoming event (useful for debugging)
        print("DefineAuthChallenge event:", event)

        if event['triggerSource'] == 'DefineAuthChallenge_Authentication':
            session = event['request'].get('session', [])

            # First authentication attempt
            if len(session) == 0:
                # Start custom authentication by presenting a challenge
                event['response'] = {
                    'challengeName': 'CUSTOM_CHALLENGE',
                    'failAuthentication': False,
                    'issueTokens': False
                }
                print("Starting custom authentication challenge")

            # Check if the user successfully completed the challenge
            elif len(session) == 1 and session[0].get('challengeResult', False):
                # Challenge passed, complete authentication
                event['response'] = {
                    'failAuthentication': False,
                    'issueTokens': True
                }
                print("Challenge passed, issuing tokens")

            # Handle failed or invalid attempts
            else:
                # Fail authentication if challenge wasn't passed
                event['response'] = {
                    'failAuthentication': True,
                    'issueTokens': False
                }
                print("Challenge failed, denying authentication")

        return event

    except Exception as e:
        print(f"Error in DefineAuthChallenge: {str(e)}")
        raise e
