import json


def lambda_handler(event, _context):    
    body = event.get("body")
    if not body:
        return {
            "statusCode": 400,
            "body": json.dumps({"message": "The request body must not be empty"}),
        }

    try:
        request = json.loads(body)
    except (json.JSONDecodeError, TypeError):
        return {
            "statusCode": 400,
            "body": json.dumps({"message": "The request body must be valid JSON"}),
        }

    if not isinstance(request, dict):
        return {
            "statusCode": 400,
            "body": json.dumps({"message": "The request body must be a JSON object"}),
        }

    title = request.get("title")
    if not isinstance(title, str) or not title.strip():
        return {
            "statusCode": 400,
            "body": json.dumps({"message": "The title must be a non-empty string"}),
        }

    task = {"title": title.strip()}

    description = request.get("description")
    if description is not None:
        if not isinstance(description, str):
            return {
                "statusCode": 400,
                "body": json.dumps({"message": "The description must be a string"}),
            }
        task["description"] = description.strip()

    return {
        "statusCode": 201,
        "body": json.dumps({"message": "Task validated successfully", "task": task}),
    }
