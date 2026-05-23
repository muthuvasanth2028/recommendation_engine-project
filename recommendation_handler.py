import boto3
import json
import os
import time

personalize_runtime = boto3.client('personalize-runtime', region_name='ap-south-1')
dynamodb = boto3.resource('dynamodb', region_name='ap-south-1')
history_table = dynamodb.Table('RecommendationHistory')

def handler(event, context):
    # Get parameters
    params = event.get('queryStringParameters') or {}
    user_id = params.get('userId')
    num_results = int(params.get('numResults', 10))

    # Validate
    if not user_id:
        return {
            'statusCode': 400,
            'headers': {'Access-Control-Allow-Origin': '*'},
            'body': json.dumps({'error': 'userId is required'})
        }

    # Get recommendations from Personalize
    response = personalize_runtime.get_recommendations(
        campaignArn=os.environ['CAMPAIGN_ARN'],
        userId=user_id,
        numResults=num_results
    )
    items = response['itemList']

    # Save to DynamoDB
    history_table.put_item(Item={
        'userId':          user_id,
        'timestamp':       str(int(time.time() * 1000)),
        'recommendations': [i['itemId'] for i in items],
        'numResults':      num_results
    })

    # Return response
    return {
        'statusCode': 200,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': json.dumps({'recommendations': items})
    }