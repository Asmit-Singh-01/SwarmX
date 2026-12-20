import numpy as np

class RelativeLocalization:
    """
    Provides relative localization and inter-agent relative state estimation
    for decentralized swarm cooperation without absolute global positioning.
    """
    
    @staticmethod
    def estimate_relative_pose(observer_agent, target_agent, noise_std=0.05):
        """
        Computes the estimated relative position and bearing of a target agent
        from the perspective of an observer agent, incorporating Gaussian sensor noise.
        
        Args:
            observer_agent: Agent instance acting as the observer.
            target_agent: Agent instance whose state is being observed.
            noise_std (float): Standard deviation of the relative measurement noise.
            
        Returns:
            dict: Contains 'relative_position' (numpy array) and 'distance' (float).
        """
        pos_observer = np.array(observer_agent.position, dtype=float)
        pos_target = np.array(target_agent.position, dtype=float)
        
        true_relative_pos = pos_target - pos_observer
        
        # Add synthetic observation noise
        noise = np.random.normal(0.0, noise_std, size=true_relative_pos.shape)
        estimated_relative_pos = true_relative_pos + noise
        
        distance = float(np.linalg.norm(estimated_relative_pos))
        
        return {
            "relative_position": estimated_relative_pos,
            "distance": distance,
            "bearing": float(np.arctan2(estimated_relative_pos[1], estimated_relative_pos[0]))
        }

    @staticmethod
    def aggregate_swarm_positions(reference_agent, peer_agents):
        """
        Aggregates relative positions of all reachable peer agents relative to a reference agent.
        
        Args:
            reference_agent: The local agent gathering situational awareness.
            peer_agents: List of other active agents in the swarm.
            
        Returns:
            dict: Mapping of peer agent IDs to their estimated relative states.
        """
        relative_map = {}
        for peer in peer_agents:
            if peer.agent_id == reference_agent.agent_id:
                continue
            relative_map[peer.agent_id] = RelativeLocalization.estimate_relative_pose(reference_agent, peer)
            
        return relative_map
