def sum_scores_by_course(records):
    result = {}
    for course, score in records:
      result[course] = result.get(course, 0)
    return result
    print(result)