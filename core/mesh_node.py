import time
import logging
import numpy as np


class MeshNode:
    """
    Represents a distributed mesh communication node for decentralized swarm coordination,
    heartbeat monitoring, and peer-to-peer message routing.
    """
    def __init__(self, node_id, host="127.0.0.1", port=5000):
        self.node_id = node_id
        self.host = host
        self.port = port
        self.peers = {}
        self.last_seen = {}
        self.is_active = True
        self.logger = logging.getLogger(f"MeshNode-{node_id}")

    def register_peer(self, peer_id, address):
        """
        Registers a peer node address in the local routing table.
        """
        self.peers[peer_id] = address
        self.last_seen[peer_id] = time.time()
        self.logger.info(f"Registered peer {peer_id} at {address}")

    def update_heartbeat(self, peer_id):
        """
        Updates the last-seen timestamp for an active peer node to prevent false failure detection.
        """
        self.last_seen[peer_id] = time.time()

    def check_dead_peers(self, timeout=5.0):
        """
        Scans the routing table and identifies peer nodes that have missed their heartbeat threshold.
        Returns a list of dead peer node identifiers.
        """
        current_time = time.time()
        dead_nodes = []
        for peer_id, timestamp in self.last_seen.items():
            if current_time - timestamp > timeout:
                dead_nodes.append(peer_id)
        return dead_nodes

    def broadcast(self, message):
        """
        Broadcasts a payload message to all known active peers in the swarm mesh.
        """
        transmitted_count = 0
        dead_peers = set(self.check_dead_peers())
        for peer_id, address in self.peers.items():
            if peer_id in dead_peers:
                continue
            # Simulated transmission to peer address
            transmitted_count += 1
        return transmitted_count

    @staticmethod
    def sync_maps(agent_a, agent_b):
        """
        Merges local occupancy maps between two mesh-connected agents.
        """
        merged = np.maximum(agent_a.local_map, agent_b.local_map)
        agent_a.local_map = merged.copy()
        agent_b.local_map = merged.copy()
        return merged
