export interface Policy {
    id: string;
    title: string;
    description: string;
    eligibilityCriteria: string;
}

export interface Query {
    question: string;
    userId: string;
}