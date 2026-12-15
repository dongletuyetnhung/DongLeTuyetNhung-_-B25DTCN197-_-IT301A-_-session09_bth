
"""Test do AI viết kèm ai_bang_tin.py. Chạy: python -m pytest -q test_ai_bang_tin.py"""
from ai_bang_tin import count_with_prefix, oldest, remove_all
from bang_tin import Node, NoticeBoard


def chain(ids):
    """Tạo bảng tin bằng cách nối node có sẵn (không cần post), gán head, tail, size."""
    board = NoticeBoard()
    for nid in reversed(ids):
        board.head = Node(nid, board.head)
        if board.tail is None:
            board.tail = board.head
    board.size = len(ids)
    return board


def test_remove_all_two_places():
    board = chain(["TB1", "KT2", "TB1", "TB3"])
    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> TB3 -> None"
    assert board.size == 2


def test_remove_all_missing():
    board = chain(["TB1", "TB2"])
    assert remove_all(board, "TB9") == 0
    assert board.to_text() == "TB1 -> TB2 -> None"


def test_count_with_prefix():
    assert count_with_prefix(chain(["KT1", "TB2", "KT3"]), "KT") == 2
    assert count_with_prefix(chain([]), "KT") == 0


def test_oldest():
    assert oldest(chain(["TB3", "TB2", "TB1"])) == "TB1"


# Cac test bo sung de phan bien ma AI viet

def test_em_remove_all_cap_nhat_tail_khi_xoa_node_cuoi():
    board = chain(["TB1", "KT2", "TB1", "TB1"])

    assert remove_all(board, "TB1") == 3
    assert board.to_text() == "KT2 -> None"
    assert board.head is board.tail
    assert board.tail.value == "KT2"
    assert board.tail.next is None
    assert board.size == 1


def test_em_remove_all_xoa_het():
    board = chain(["TB1", "TB1", "TB1"])

    assert remove_all(board, "TB1") == 3
    assert board.to_text() == "None"
    assert board.head is None
    assert board.tail is None
    assert board.size == 0


def test_em_count_with_prefix_khong_co_ket_qua_va_tat_ca_khop():
    board = chain(["KT1", "KT2", "KT3"])

    assert count_with_prefix(board, "TB") == 0
    assert count_with_prefix(board, "KT") == 3
    assert board.to_text() == "KT1 -> KT2 -> KT3 -> None"
    assert board.size == 3


def test_em_oldest_bang_tin_rong():
    board = chain([])

    assert oldest(board) is None


def test_em_oldest_mot_node():
    board = chain(["TB1"])

    assert oldest(board) == "TB1"


def test_em_remove_all_cap_nhat_tail_khi_xoa_mot_node_cuoi():
    board = chain(["TB1", "KT2", "TB1"])

    assert remove_all(board, "TB1") == 2
    assert board.to_text() == "KT2 -> None"
    assert board.tail is board.head
    assert board.tail.value == "KT2"
    assert board.tail.next is None
    assert board.size == 1
