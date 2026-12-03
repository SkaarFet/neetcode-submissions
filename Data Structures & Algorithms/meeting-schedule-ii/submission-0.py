"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        ''' 
        [(0,40),(5,10),(15,20)]
        start = [0, 5, 15]
        end   = [10,20,40]
        '''
        # sort the times by start & end times
        start = sorted(i.start for i in intervals)
        end = sorted(i.end for i in intervals)

        s = e = 0
        res = count = 0

        while s < len(intervals):
            if start[s] < end[e]:
                count += 1
                s += 1
            else:
                 e += 1
                 count -= 1

            res = max(res, count)

        return res

        
        

