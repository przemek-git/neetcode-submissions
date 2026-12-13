class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adjList = defaultdict(list)

        for course, requirement in prerequisites:
            adjList[course].append(requirement)
            adjList[requirement]

        canBeCompleted: set[int] = set()
        visiting: set[int] = set()

        def checkIfCanBeCompleted(course, requirements):
            if course in canBeCompleted:
                return True
            if course in visiting:
                return False
            
            if len(requirements) == 0:
                canBeCompleted.add(course)
                return True

            visiting.add(course)
            for req in requirements:
                if not checkIfCanBeCompleted(req, adjList[req]):
                    return False
            visiting.remove(course)
            
            canBeCompleted.add(course)
            return True 



        for course, requirements in adjList.items():
            if not checkIfCanBeCompleted(course, requirements):
                return False

        return True
