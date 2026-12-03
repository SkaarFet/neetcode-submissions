"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        '''
        T: O(n log n)
        S: O(1)
        '''

        # sort by start time
        intervals.sort(key=lambda i: i.start)

        # comare the previous interval end time by the curr start time
        for i in range(1, len(intervals)):
            i1 = intervals[i - 1]
            i2 = intervals[i]

            if i1.end > i2.start:
                return False

        return True