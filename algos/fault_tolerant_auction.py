from algos.market_auction import MarketAuction

class FaultTolerantAuctionManager:
    """
    Monitors active agent node failures and triggers immediate re-auctioning 
    of abandoned exploration frontiers to online swarm peers.
    """
    @staticmethod
    def handle_failed_agents(active_allocations, active_agents, failed_agent_ids, unassigned_frontiers):
        """
        Reclaims frontiers assigned to dead nodes and redistributes them 
        to active healthy swarm agents.
        """
        reclaimed_frontiers = list(unassigned_frontiers)
        
        # Identify and reclaim tasks assigned to failed agents
        for agent_id in failed_agent_ids:
            if agent_id in active_allocations:
                frontier = active_allocations.pop(agent_id)
                if frontier is not None:
                    reclaimed_frontiers.append(frontier)
                    
        # Filter active agents to exclude failed ones
        healthy_agents = [agent for agent in active_agents if agent.agent_id not in failed_agent_ids]
        
        # Re-run auction for reclaimed and unassigned frontiers using MarketAuction
        if reclaimed_frontiers and healthy_agents:
            new_allocations = MarketAuction.run_auction(healthy_agents, reclaimed_frontiers)
            active_allocations.update(new_allocations)
            
        return active_allocations
