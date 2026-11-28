
import os
import json
from pathlib import Path
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.ai.contentunderstanding import ContentUnderstandingClient

load_dotenv(Path(__file__).resolve().parent / ".env")

client = ContentUnderstandingClient(
    endpoint=os.environ["CONTENTUNDERSTANDING_ENDPOINT"],
    credential=AzureKeyCredential(
        os.environ["CONTENTUNDERSTANDING_KEY"]
    ),
    api_version="2025-11-01"
)

print("Endpoint:", os.environ["CONTENTUNDERSTANDING_ENDPOINT"])
print("Analyzer:", os.environ["ANALYZER_ID"])
print("Analyzing video...")

poller = client.begin_analyze_binary(
    analyzer_id=os.environ["ANALYZER_ID"],
    binary_input=Path(os.environ["VIDEO_PATH"]).read_bytes(),
    content_type="video/mp4"
)

print("Video submitted to Azure.")

result = poller.result()

print("Azure analysis completed.")

output = result.as_dict()

print(json.dumps(output, indent=4))

with open("results.json", "w", encoding="utf-8") as file:
    json.dump(output, file, indent=4)

print("Analysis completed successfully!")
