import React, { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import { GitBranch, Activity, Clock } from 'lucide-react';
import { WorkflowCard } from '../components/DashboardComponents';
import { workflowService } from '../services/api';
import { Link } from 'react-router-dom';

const Workflows = () => {
  const [workflows, setWorkflows] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchWorkflows = async () => {
      try {
        const res = await workflowService.getAll();
        setWorkflows(res.data || []);
      } catch (err) {
        console.error("Failed to fetch workflows", err);
      } finally {
        setLoading(false);
      }
    };
    
    fetchWorkflows();
    const interval = setInterval(fetchWorkflows, 3000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="space-y-8 max-w-7xl mx-auto">
      <div className="flex flex-col md:flex-row md:items-center justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">All Workflows</h1>
          <p className="text-muted-foreground mt-1">Complete history of AI orchestration tasks.</p>
        </div>
      </div>

      <div className="bg-card border border-border rounded-2xl overflow-hidden shadow-sm p-6">
        {loading && workflows.length === 0 ? (
          <div className="text-center py-20 text-muted-foreground">Loading workflows...</div>
        ) : workflows.length === 0 ? (
          <div className="text-center py-20 text-muted-foreground">No workflows found. Trigger a webhook to start one.</div>
        ) : (
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {workflows.map((wf) => (
              <motion.div
                key={wf.id}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.4 }}
              >
                <Link to={`/workflow/${wf.id}`} className="block h-full">
                  <WorkflowCard workflow={wf} />
                </Link>
              </motion.div>
            ))}
          </div>
        )}
      </div>
    </div>
  );
};

export default Workflows;
