import pytest

from estimates.main import *

class TestAll(object):

    def proof_complete(self, capsys):
        captured = capsys.readouterr()
        assert captured.out.endswith("Proof complete!\n")

    def test_linarith_solution(self, capsys):
        linarith_solution()
        self.proof_complete(capsys)

    def test_linarith_false_goal_example(self, capsys):
        linarith_failure_example()
        captured = capsys.readouterr()
        assert captured.out.endswith("The counterexample proves the goal to be false.\n")

    def test_linarith_failure_example(self, capsys):
        p = ProofAssistant()
        x = p.var("pos_real", "x")
        p.assume(x < 2, "h1")
        p.begin_proof(x ** 2 < 3)
        p.use(Linarith(verbose=True))
        captured = capsys.readouterr()
        assert captured.out.endswith("Linear arithmetic was unable to prove goal.\n")

    def test_case_split_solution(self, capsys):
        case_split_solution()
        self.proof_complete(capsys)
    
    def test_split_solution(self, capsys):
        split_solution()
        self.proof_complete(capsys)
    
    def test_pigeonhole_solution(self, capsys):
        pigeonhole_solution()
        self.proof_complete(capsys)

    def test_ineq_solution(self, capsys):
        ineq_solution()
        self.proof_complete(capsys)

    def test_ineq_solution2(self, capsys):
        ineq_solution2()
        self.proof_complete(capsys)

    def test_min_max_solution(self, capsys):
        min_max_solution()
        self.proof_complete(capsys)

    def test_nonnegative_solution(self, capsys):
        nonnegative_solution()
        self.proof_complete(capsys)

    def test_positive_solution(self, capsys):
        positive_solution()
        self.proof_complete(capsys)

    def test_trivial_solution(self, capsys):
        trivial_solution()
        self.proof_complete(capsys)

    def test_loglinarith_solution(self, capsys):
        loglinarith_solution()
        self.proof_complete(capsys)

    def test_loglinarith_hard_solution(self, capsys):
        loglinarith_hard_solution()
        self.proof_complete(capsys)

    def test_loglinarith_failure_example(self, capsys):
        loglinarith_failure_example()
        captured = capsys.readouterr()
        assert "Feasible with the following values, for an unbounded order of magnitude X:" in captured.out

    def test_amgm_solution(self, capsys):
        amgm_solution()
        self.proof_complete(capsys)

    def test_bracket_submult_solution(self, capsys):
        bracket_submult_solution()
        self.proof_complete(capsys)

    def test_loglinarith_hard_solution2(self, capsys):
        loglinarith_hard_solution2()
        self.proof_complete(capsys)

    def test_littlewood_paley_solution(self, capsys):
        littlewood_paley_solution()
        self.proof_complete(capsys)

    def test_complex_littlewood_paley_solution(self, capsys):
        complex_littlewood_paley_solution()
        self.proof_complete(capsys)

    def test_subst_solution(self, capsys):
        subst_solution()
        self.proof_complete(capsys)

    def test_subst_all_solution(self, capsys):
        subst_all_solution()
        self.proof_complete(capsys)

    def test_subst_all_solution_reversed(self, capsys):
        subst_all_solution_reversed()
        self.proof_complete(capsys)

    def test_sympy_simplify_solution(self, capsys):
        sympy_simplify_solution()
        self.proof_complete(capsys)

    def test_loglinarith_greaterthan_not_reversed(self, capsys):
        """x > y must not prove Theta(y) >= Theta(x)."""
        from estimates.order_of_magnitude import Theta
        p = ProofAssistant()
        x, y = p.var("pos_real", "x"), p.var("pos_real", "y")
        p.assume(x > y, "h")
        p.begin_proof(Theta(y) >= Theta(x))
        p.use(LogLinarith())
        out = capsys.readouterr().out
        assert "Proof complete!" not in out
        assert "unable to prove goal" in out

    def test_loglinarith_gt_does_not_flip(self, capsys):
        """a > b must not prove a ≲ b (regression for swapped Theta args)."""
        p = ProofAssistant()
        a = p.var("pos_real", "a")
        b = p.var("pos_real", "b")
        p.assume(a > b, "h")
        p.begin_proof(lesssim(a, b))
        p.use(LogLinarith())
        captured = capsys.readouterr()
        assert "Proof complete!" not in captured.out
        assert "unable to prove goal" in captured.out

    def test_loglinarith_gt_proves_gtrsim(self, capsys):
        p = ProofAssistant()
        a = p.var("pos_real", "a")
        b = p.var("pos_real", "b")
        p.assume(a > b, "h")
        p.begin_proof(gtrsim(a, b))
        p.use(LogLinarith())
        self.proof_complete(capsys)
