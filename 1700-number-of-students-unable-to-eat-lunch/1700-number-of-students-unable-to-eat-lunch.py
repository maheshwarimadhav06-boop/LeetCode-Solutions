class Solution(object):
    def countStudents(self, students, sandwiches):
        """
        :type students: List[int]
        :type sandwiches: List[int]
        :rtype: int
        """
        queue = deque(students)
        count = 0
        i = 0
        while queue and count < len(queue):
            if queue[0] == sandwiches[i]:
                queue.popleft()
                i = i+1
                count = 0
            else:
                student = queue.popleft()
                queue.append(student)
                count += 1
        return len(queue)

