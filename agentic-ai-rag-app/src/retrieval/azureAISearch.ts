import { SearchClient, SearchIndexClient, AzureKeyCredential } from "@azure/search-documents";
import { Policy } from "../types";

const endpoint = "YOUR_AZURE_SEARCH_ENDPOINT";
const apiKey = "YOUR_AZURE_SEARCH_API_KEY";
const indexName = "YOUR_INDEX_NAME";

const searchClient = new SearchClient(endpoint, indexName, new AzureKeyCredential(apiKey));

export async function searchPolicies(query: string): Promise<Policy[]> {
    const searchResults = await searchClient.search<Policy>(query);
    const policies: Policy[] = [];

    for await (const result of searchResults.results) {
        policies.push(result.document);
    }

    return policies;
}