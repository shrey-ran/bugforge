#!/bin/bash
# Script to setup Vertex AI Code Repository Indexing
# Requirement: gcloud gemini code-repository-indexes create for the private repo

if [ -z "$PROJECT_ID" ] || [ -z "$REGION" ]; then
    echo "Please set PROJECT_ID and REGION"
    echo "Usage: PROJECT_ID=my-project REGION=us-central1 ./setup_indexing.sh"
    exit 1
fi

INDEX_NAME="private-repo-index"

echo "Creating Code Repository Index in Vertex AI..."
# Note: Ensure Developer Connect is enabled and connected to your Git provider
# Reference from Phase 2
gcloud gemini code-repository-indexes create ${INDEX_NAME} \
    --project=${PROJECT_ID} \
    --location=${REGION} \
    --description="Index for private codebase grounding via Developer Connect"

echo "Index creation requested. Check Google Cloud Console for status."
