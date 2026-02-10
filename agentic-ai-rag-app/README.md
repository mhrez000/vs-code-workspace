# Agentic AI RAG Application

## Overview
The Agentic AI RAG Application is designed to assist customers with inquiries regarding company policies using a Retrieval-Augmented Generative (RAG) approach. This application leverages Azure AI Search to retrieve relevant policy information and provide accurate responses to user queries.

## Project Structure
```
agentic-ai-rag-app
├── src
│   ├── app.ts                # Entry point of the application
│   ├── agents
│   │   └── policyAgent.ts    # Handles customer inquiries related to policies
│   ├── retrieval
│   │   └── azureAISearch.ts  # Interacts with Azure AI Search for policy retrieval
│   ├── policies
│   │   └── policyData.ts     # Contains policy data used in the application
│   ├── routes
│   │   └── index.ts          # Defines API endpoints for the application
│   └── types
│       └── index.ts          # Type definitions for policies and queries
├── package.json               # npm configuration file
├── tsconfig.json              # TypeScript configuration file
└── README.md                  # Documentation for the project
```

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   cd agentic-ai-rag-app
   ```

2. Install dependencies:
   ```
   npm install
   ```

3. Configure Azure AI Search:
   - Ensure you have an Azure account and set up Azure AI Search.
   - Update the configuration in `src/retrieval/azureAISearch.ts` with your Azure credentials.

4. Run the application:
   ```
   npm start
   ```

## Usage
- The application exposes API endpoints for customers to ask questions about policies.
- Use the `/api/policies` endpoint to retrieve policy information based on user queries.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.