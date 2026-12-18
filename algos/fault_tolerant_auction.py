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
        
        Parameters:
            active_allocations (dict): Mapping of agent_id -> assigned frontier.
            active_agents (list): List of currently active/healthy agent instances.
            failed_agent_ids (list): List or set of failed agent identifiers.
            unassigned_frontiers (list): List of currently unassigned frontier coordinates.
            
        Returns:
            dict: Updated task allocations after re-auctioning.
        """
        reclaimed_frontiers = []
        updated_allocations = {}

        # Filter existing allocations and collect tasks from failed agents
        for agent_id, frontier in active_allocations.items():
            if agent_id in failed_agent_ids:
                if frontier is not None:
                    reclaimed_frontiers.append(frontier)
            else:
                updated_allocations[agent_id] = frontier

        # Combine reclaimed frontiers with any existing unassigned frontiers
        total_unassigned = list(unassigned_frontiers) + reclaimed_frontiers

        if not total_unassigned or not active_agents:
            return updated_allocations

        # Run market auction to redistribute reclaimed and unassigned tasks
        new_allocations = MarketAuction.run_auction(active_agents, total_unassigned)
        
        # Merge newly assigned tasks with unaffected allocations
        for agent_id, frontier in new_allocations.items():
            updated_allocations[agent_id] = frontier

        return updated_allocations
