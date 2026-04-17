from repositories.score import (
    get_student_scores,
    create_score,
    get_score_by_stu_and_exam,
    update_score,
    delete_score
)
from schemas.score import ScoreRegistration
from fastapi import HTTPException


def get_score_service(db, stu_id: int):
    try:
        student_score = get_student_scores(db, stu_id)
        if student_score:
            student_information = student_score[0].student
            student_exam = []
            for exam in student_score:
                exam_dict = {'exam_order': exam.exam_order, 'score': exam.score}
                student_exam.append(exam_dict)

            scores = [s.get('score') for s in student_exam]
            avg_score = sum(scores) / len(scores)
            max_score = max(scores)
            min_score = min(scores)

            student_score_ls = [{
                'stu_id': student_information.stu_id,
                'stu_name': student_information.name,
                'stu_score': student_exam,
                'avg_score': avg_score,
                'max_score': max_score,
                'min_score': min_score
            }]
            return student_score_ls
        return None
    except Exception as e:
        print(f"学生成绩查询异常: {e}")
        db.rollback()
        return None
    finally:
        db.close()


def score_registration_service(db, sco: ScoreRegistration):
    try:
        score_data = {
            'stu_id': sco.stu_id,
            'exam_order': sco.exam_order,
            'score': sco.score
        }
        new_score = create_score(db, score_data)
        return [{'stu_id': new_score.stu_id, 'exam_order': new_score.exam_order, 'score': new_score.score}]
    except Exception as e:
        print(f"成绩录入异常: {e}")
        db.rollback()
        return None
    finally:
        db.close()


def score_update_service(db, sco: ScoreRegistration):
    try:
        result = update_score(db, sco.stu_id, sco.exam_order, sco.score)
        if result:
            return [{'stu_id': result.stu_id, 'exam_order': result.exam_order, 'score': result.score}]
        return None
    except Exception as e:
        print(f"成绩更新异常: {e}")
        db.rollback()
        return None
    finally:
        db.close()


def score_delete_service(db, stu_id: int, exam_order: int):
    try:
        result = delete_score(db, stu_id, exam_order)
        if result:
            if exam_order != 0:
                return [{'stu_id': result[0].stu_id, 'exam_order': result[0].exam_order, 'score': result[0].score}]
            else:
                ls = [{'exam_order': s.exam_order, 'score': s.score} for s in result]
                return [{'stu_id': result[0].stu_id, 'score': ls}]
        return None
    except Exception as e:
        print(f"学生成绩删除异常: {e}")
        db.rollback()
        return None
    finally:
        db.close()
