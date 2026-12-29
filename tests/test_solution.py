"""Check that the solo solution follows open passages from the current cell."""

from maze import Maze


def test_solution_prefers_shortcut_and_follows_player():
    maze = Maze()
    # A square with a direct route along the top or a detour via the bottom.
    for i in (0, 1):
        maze.cells[0][i].bottom = maze.cells[1][i].top = False
        maze.cells[i][0].right = maze.cells[i][1].left = False
    maze.goal_pos = (0, 1)
    assert maze.solution((0, 0)) == [(0, 0), (0, 1)]
    assert maze.solution((1, 1)) == [(1, 1), (0, 1)]

    # The same route must now go around the closed wall.
    maze.cells[0][0].right = maze.cells[0][1].left = True
    assert maze.solution((0, 0)) == [(0, 0), (1, 0), (1, 1), (0, 1)]


def test_solution_at_goal_or_cut_off():
    maze = Maze()
    assert maze.solution(maze.goal_pos) == [maze.goal_pos]
    assert maze.solution(maze.start_pos) == []
