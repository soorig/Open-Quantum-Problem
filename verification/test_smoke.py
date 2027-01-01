"""Minimal smoke test ensuring the verification environment is configured."""

import networkx as nx
import numpy as np
import scipy.linalg as la


def test_path_unitary_continuous_time_walk():
    """Verify U(t) = exp(-i t A) is unitary for a small path graph P_4."""
    g = nx.path_graph(4)
    adj = nx.to_numpy_array(g, dtype=complex)
    t = 1.25
    u = la.expm(-1j * t * adj)
    identity = np.eye(4, dtype=complex)
    assert np.allclose(u.conj().T @ u, identity, atol=1e-12)
