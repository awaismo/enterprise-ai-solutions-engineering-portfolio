terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = var.aws_region
}

resource "aws_s3_bucket" "ai_call_recordings" {
  bucket = var.call_recordings_bucket
}

resource "aws_sqs_queue" "call_events" {
  name = "voice-ai-call-events"
}

resource "aws_lambda_function" "call_event_processor" {
  function_name = "voice-ai-call-event-processor"
  role          = var.lambda_role_arn
  handler       = "handler.lambda_handler"
  runtime       = "python3.11"
  filename      = "lambda.zip"

  environment {
    variables = {
      CALL_RECORDINGS_BUCKET = aws_s3_bucket.ai_call_recordings.bucket
      CALL_EVENTS_QUEUE      = aws_sqs_queue.call_events.url
    }
  }
}

# Illustrative only:
# In production, add IAM least privilege, encryption, VPC controls,
# logging, alarms, CI/CD, secrets management and compliance controls.
