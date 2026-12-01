class Solution:
    def numRabbits(self, answers):
        count = {}

        for i in answers:
            if i in count:
                count[i] += 1
            else:
                count[i] = 1

        total = 0

        for key in count:
            group = key + 1
            rabbits = count[key]

            total += ((rabbits + group - 1) // group) * group

        return total