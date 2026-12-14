import pytest
import json
from task_manager.create_task.app import lambda_handler

@pytest.fixture
def api_gateway_event():
    return {
        "httpMethod": "POST",
        "path": "/articles",
        "headers": {
            "Content-Type": "application/json"
        },
        "body": None
    }
def test_lambda_handler(api_gateway_event):
    api_gateway_event["body"] = '{"title":"lambda Aws learning"}'
    response = lambda_handler(api_gateway_event,None)
    assert response["statusCode"] ==  201
    assert json.loads(response["body"]) ==  {"message": "Task validated successfully", "task": {"title":"lambda Aws learning"}}

def test_lambda_handler_empty_body(api_gateway_event):

    response = lambda_handler(api_gateway_event,None)
    assert response["statusCode"] ==  400
    assert json.loads(response["body"]) ==  {"message": "The request body must not be empty"}
                        
def test_lambda_handler_invalid_body(api_gateway_event):
    api_gateway_event["body"] = '"title":"learning aws lambda"}'
    response = lambda_handler(api_gateway_event,None)

    assert response["statusCode"] ==  400
    assert json.loads(response["body"]) ==  {"message": "The request body must be valid JSON"}

@pytest.mark.parametrize("title",[None,""," ",123,[]])  
def test_lambda_handler_invalid_title(api_gateway_event,title):

    api_gateway_event["body"]=json.dumps({"title": title})
    context = None
    response = lambda_handler(api_gateway_event,context)

    assert response["statusCode"] ==  400
    assert json.loads(response["body"]) ==  {"message": 'The title must be a non-empty string'}
   
