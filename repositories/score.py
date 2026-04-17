from models.score import Score
from typing import Dict, Any


def get_student_scores(db, stu_id: int):
    return db.query(Score).filter(
        Score.stu_id == stu_id,
        Score.is_deleted == 0
    ).all()


def create_score(db, score_data: Dict[str, Any]):
    new_score = Score(**score_data)
    db.add(new_score)
    db.commit()
    db.refresh(new_score)
    return new_score


def get_score_by_stu_and_exam(db, stu_id: int, exam_order: int):
    return db.query(Score).filter(
        Score.stu_id == stu_id,
        Score.exam_order == exam_order
    ).first()


def update_score(db, stu_id: int, exam_order: int, new_score: float):
    student_score = get_score_by_stu_and_exam(db, stu_id, exam_order)
    if student_score:
        student_score.score = new_score
        db.commit()
    return student_score


def delete_score(db, stu_id: int, exam_order: int):
    if exam_order != 0:
        student_score = db.query(Score).filter(
            Score.stu_id == stu_id,
            Score.exam_order == exam_order,
            Score.is_deleted != 1
        ).first()
        if student_score:
            student_score.is_deleted = 1
            db.commit()
            return [student_score]
    else:
        student_cnt = db.query(Score).filter(Score.stu_id == stu_id).update({"is_deleted": 1})
        db.commit()
        if student_cnt:
            return db.query(Score).filter(Score.stu_id == stu_id).all()
    return None
