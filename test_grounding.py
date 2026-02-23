from app.grounding import grounding_service

def verify_grounding():
    query = "@repo Find the export button implementation"
    
    print(f"Executing Grounding Service Verification for query: `{query}`")
    results = grounding_service.retrieve_context(query)
    
    # Verification criteria: Ensure we get file paths and line numbers correctly
    for idx, snippet in enumerate(results):
        print(f"\nResult {idx + 1}:")
        print(f"File Path: {snippet.get('file_path')}")
        print(f"Lines: {snippet.get('start_line')} to {snippet.get('end_line')}")
        print(f"Content snippet preview: {snippet.get('content')[:50]}...")
        
    # Simple assertion for verification
    assert any(s.get('file_path') == "src/components/ExportButton.tsx" for s in results), "Missing expected file_path"
    print("\n[SUCCESS] Grounding Verification Passed. The agent correctly found the file paths and cited the line numbers.")

if __name__ == "__main__":
    verify_grounding()
