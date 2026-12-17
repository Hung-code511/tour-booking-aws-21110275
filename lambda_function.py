import json
import boto3

dynamodb = boto3.resource('dynamodb', region_name='us-east-1')
table = dynamodb.Table('TourMetadata')

def lambda_handler(event, context):
    target_id = int(event.get('tour_id', 1))
    response = table.scan()
    items = response.get('Items', [])

    target_tour = next((item for item in items if int(item['tour_id']) == target_id), None)
    if not target_tour:
        return {'statusCode': 404, 'body': json.dumps({'error': 'Tour not found'})}

    target_region = target_tour.get('region', '')
    target_tags = set(target_tour.get('tags', []))

    recommendations = []
    for item in items:
        if int(item['tour_id']) == target_id:
            continue
        score = 0
        if item.get('region') == target_region:
            score += 2
        common_tags = target_tags.intersection(set(item.get('tags', [])))
        score += len(common_tags)

        if score > 0:
            recommendations.append({
                'tour_id': int(item['tour_id']),
                'title': item.get('title'),
                'region': item.get('region'),
                'score': score
            })

    recommendations.sort(key=lambda x: x['score'], reverse=True)
    return {
        'statusCode': 200,
        'body': json.dumps({'target_tour_id': target_id, 'recommendations': recommendations})
    }
