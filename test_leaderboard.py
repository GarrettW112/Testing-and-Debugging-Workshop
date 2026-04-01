import pytest
from leaderboard import Leaderboard


def test_add_player():
    lb = Leaderboard()
    lb.add_player("Alice")
    assert len(lb) == 1


def test_add_player_with_initial_score():
    lb = Leaderboard()
    lb.add_player("Alice", initial_score=500)
    assert lb.get_top_n(1) == [("Alice", 500)]


def test_add_player_except():
    lb = Leaderboard()
    lb.add_player("Alice")
    with pytest.raises(ValueError):
        lb.add_player("Alice")
    with pytest.raises(ValueError):
        lb.add_player("Bob", initial_score=-10)

def test_record_match_updates_scores():
    lb = Leaderboard()
    lb.add_player("Alice", 100)
    lb.add_player("Bob", 100)
    lb.record_match("Alice", "Bob")
    assert lb.get_top_n(2) == [("Alice", 110), ("Bob", 90)]

def test_record_match_except_and_floor():
    lb = Leaderboard()
    lb.add_player("Alice", 10)
    lb.add_player("Bob", 5)
    
    with pytest.raises(KeyError):
        lb.record_match("Doe", "Bob")
    with pytest.raises(KeyError):
        lb.record_match("Alice", "Doe")
        
    with pytest.raises(ValueError):
        lb.record_match("Alice", "Bob", 0)
        
    lb.record_match("Alice", "Bob", 10)
    assert lb.get_top_n(2) == [("Alice", 20), ("Bob", 0)]


def test_get_rank():
    lb = Leaderboard()
    lb.add_player("Alice", 300)
    lb.add_player("Bob", 100)
    lb.add_player("Carol", 200)
    assert lb.get_rank("Alice") == 1
    assert lb.get_rank("Carol") == 2
    assert lb.get_rank("Bob") == 3

def test_get_rank_and_top_n_except():
    lb = Leaderboard()
    with pytest.raises(KeyError):
        lb.get_rank("Doe")
        
    with pytest.raises(ValueError):
        lb.get_top_n(-1)

def test_get_percentile():
    lb = Leaderboard()
    
    with pytest.raises(KeyError):
        lb.get_percentile("Doe")

    lb.add_player("Alice", 100)
    assert lb.get_percentile("Alice") == 100.0

    lb.add_player("Bob", 50)
    lb.add_player("Charlie", 150)

    assert lb.get_percentile("Charlie") == 66.67
    assert lb.get_percentile("Bob") == 0.0

def test_apply_bonus():
    lb = Leaderboard()
    lb.add_player("Alice", 100)
    
    with pytest.raises(KeyError):
        lb.apply_bonus("Doe", 1.5)
        
    with pytest.raises(ValueError):
        lb.apply_bonus("Alice", -0.5)

    lb.apply_bonus("Alice", 1.5)
    assert lb.get_top_n(1) == [("Alice", 150)]