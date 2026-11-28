# AI-Powered Video Information Extraction

## Project Overview

A multimodal AI application designed to extract structured business and marketing insights from video testimonials using Microsoft Foundry, Azure Content Understanding and the Python SDK.

This project applies AI-powered information extraction to a real-world digital marketing use case.

## Technologies Used

- Microsoft Foundry
- Azure Content Understanding
- Azure Blob Storage
- Python
- Azure Python SDK
- Azure CLI
- REST API
- JSON
- GitHub Codespaces
- Git version control

## Custom Analyzer Schema

The analyzer is configured to extract ten custom fields:

| Field | Purpose |
|---|---|
| BusinessName | Business identification |
| SpeakerName | Interviewee identification |
| SpeakerCredentials | Professional qualifications |
| MarketingChallenges | Previous marketing challenges |
| PatientGrowth | Changes in patient acquisition |
| MarketingExpenses | Changes in marketing costs |
| FinancialImpact | Financial performance insights |
| TestimonialSummary | Testimonial information |
| Keyquotes | Important testimonial information |
| InterviewerRating | Interviewer communication assessment |

## Implementation Process

1. Configure an Azure Foundry resource.
2. Create an Azure Blob Storage account.
3. Define a custom video analysis schema.
4. Build a reusable Content Understanding analyzer.
5. Retrieve the Analyzer ID using Azure CLI and REST API.
6. Configure Python SDK authentication.
7. Submit an MP4 video programmatically.
8. Retrieve and export structured analysis results as JSON.

## Technical Challenges and Solutions

| Challenge | Solution |
|---|---|
| Deleted Azure Storage Account | Recovered storage through Azure Portal |
| Storage access issues | Configured RBAC and managed identity permissions |
| Missing Analyzer ID in Studio | Retrieved the analyzer through Azure CLI and REST API |
| Missing Python dependencies | Installed required SDK packages |
| Environment configuration errors | Configured environment variables using python-dotenv |
| Analyzer not found | Aligned SDK requests with API version 2025-11-01 |
| File path errors | Corrected the Codespaces working directory |

## Running the Application

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

Configure the environment variables using `.env.example`.

Place an MP4 video in the project directory and execute:

```bash
python main.py
```

## Business Applications

- Automated customer testimonial analysis
- Marketing performance information extraction
- Sales call intelligence
- Customer feedback analysis
- Medical practice marketing analysis
- Automated business reporting

## Skills Demonstrated

- Multimodal AI implementation
- Schema-driven information extraction
- Prompt engineering
- Cloud resource configuration
- SDK and REST API integration
- Authentication and access management
- Technical troubleshooting
- Structured JSON processing

## Reference

Based on Microsoft Learn's AI-powered information extraction training, with an independently customized business application.

## Security

API credentials and private video files are excluded from the public repository.

## Screenshots

### Video Analysis Results
![Analysis Results](Screenshots/Video-Analysis-Results.png)

### Custom Analyzer Fields
![Custom Fields](Screenshots/VideoAnalysis-Custom-Fields.png)