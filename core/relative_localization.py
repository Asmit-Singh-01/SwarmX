import numpy as np


class RelativeLocalization:
    """
    Provides relative localization and inter-agent relative state estimation
    for decentralized swarm cooperation without absolute global positioning.
    """

    @staticmethod
    def estimate_relative_pose(observer_agent, target_agent, noise_std=0.05):
        pos_observer = np.array(observer_agent.position, dtype=float)
        pos_target = np.array(target_agent.position, dtype=float)

        true_relative_pos = pos_target - pos_observer
        noise = np.random.normal(0.0, noise_std, size=true_relative_pos.shape)
        estimated_relative_pos = true_relative_pos + noise

        distance = float(np.linalg.norm(estimated_relative_pos))
        return {
            "relative_position": estimated_relative_pos,
            "distance": distance,
            "bearing": float(np.arctan2(estimated_relative_pos[1], estimated_relative_pos[0])),
        }

    @staticmethod
    def aggregate_swarm_positions(reference_agent, peer_agents):
        relative_map = {}
        for peer in peer_agents:
            if peer.agent_id == reference_agent.agent_id:
                continue
            relative_map[peer.agent_id] = RelativeLocalization.estimate_relative_pose(reference_agent, peer)
        return relative_map


class RelativeLocalizationEngine(RelativeLocalization):
    """Compatibility wrapper for tests expecting RelativeLocalizationEngine."""

    @staticmethod
    def compute_pairwise_distances(positions, noise_std=0.0):
        pts = np.asarray(positions, dtype=float)
        diff = pts[:, None, :] - pts[None, :, :]
        dists = np.linalg.norm(diff, axis=-1)
        if noise_std > 0.0:
            dists = dists + np.random.normal(0.0, noise_std, size=dists.shape)
        return dists
