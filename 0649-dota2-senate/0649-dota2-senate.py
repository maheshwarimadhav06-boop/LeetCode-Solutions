class Solution(object):
    def predictPartyVictory(self, senate):
        """
        :type senate: str
        :rtype: str
        """
        radiant = deque()
        dire = deque()
        for i, s in enumerate(senate):
            if s == "R":
                radiant.append(i)
            else:
                dire.append(i)
        while radiant and dire:
            r = radiant.popleft()
            d = dire.popleft()
            if r<d:
                radiant.append(r+len(senate))
            else:
                dire.append(d+len(senate))
        if radiant:
            return "Radiant"
        else:
            return "Dire"
        