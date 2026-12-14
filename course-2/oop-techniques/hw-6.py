class Project:
    def __init__(self, name: str, assigned_tasks: list[Task]):
        self.name = name
        self.assigned_tasks = assigned_tasks

    def __str__(self):
        tasks = []
        for task in self.assigned_tasks:
            print(task)
            tasks.append(task.__str__())
        return f"Project: {self.name}\nTasks:{tasks}"

    def get_workers(self):
        assigned_workers = []
        for task in self.assigned_tasks:
            assigned_workers.append(task.get_workers)
        return assigned_workers

    def get_tasks(self):
        return self.assigned_tasks

class Task:
    def __init__(self, name: str, assigned_workers: list[Worker]):
        self.name = name
        self.__assigned_workers = assigned_workers

    def __str__(self):
        return f"{self.name}\nWorkers:{self.__assigned_workers}"

    def get_workers(self):
        return self.__assigned_workers

class Worker:
    def __init__(self, name: str, is_employee: bool, is_contractor: bool):
        self.name = name
        self._is_employee = is_employee
        self._is_contractor = is_contractor

    def __str__(self):
        if self._is_contractor: return f"{self.name}, contractor"
        if self._is_employee: return f"{self.name}, employee"
        return self.name

    def __employment_status__(self):
        if self._is_contractor: return "Contractor"
        if self._is_employee: return "Employee"
        return "N/A"

worker1 = Worker("Matti Meikäläinen", True, False)
worker2 = Worker("Maija Meikäläinen", False, True)

task1 = Task("Test code", [worker1])
task2 = Task("Debug code", [worker1, worker2])

project = Project("Finish code", [task1, task2])

print(project)