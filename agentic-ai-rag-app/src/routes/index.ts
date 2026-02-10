import { Router } from 'express';
import { PolicyAgent } from '../agents/policyAgent';

const router = Router();
const policyAgent = new PolicyAgent();

router.post('/ask', async (req, res) => {
    const { question } = req.body;
    try {
        const answer = await policyAgent.askPolicyQuestion(question);
        res.json({ answer });
    } catch (error) {
        res.status(500).json({ error: 'An error occurred while processing your request.' });
    }
});

router.get('/policies/:id', async (req, res) => {
    const { id } = req.params;
    try {
        const policyDetails = await policyAgent.retrievePolicyDetails(id);
        res.json(policyDetails);
    } catch (error) {
        res.status(404).json({ error: 'Policy not found.' });
    }
});

export function setRoutes(app) {
    app.use('/api', router);
}