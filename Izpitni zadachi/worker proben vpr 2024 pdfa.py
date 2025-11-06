class Worker:
    def __init__ (self, worker_num, fname, lname, work_experience_company, total_years_experience, salary, age):
        self.worker_num = worker_num
        self.fname = fname
        self.lname = lname
        self.work_experience_company = work_experience_company
        self.total_years_experience = total_years_experience
        self.salary = salary
        self.age = age
    def worker_information(self):
        print(f'{self.worker_num}, {self.fname}, {self.lname}, {self.work_experience_company}, {self.total_years_experience}, \
              {self.salary}, {self.age}')
    def salary_bonus(self):
        if self.work_experience_company >= 5 and self.work_experience_company <= 10:
            self.salary*=1.015
        elif self.work_experience_company > 10:
            self.salary*=1.02
        elif self.work_experience_company < 5:
            self.salary*= 1.005

n = int(input('number of workers: '))
workers_list =[]
for i in range(n):
    worker_num = input()
    fname = input()
    lname = input()
    work_experience_company = int(input())
    total_years_experience = int(input())
    salary = float(input())
    age = int(input())
    worker = Worker(worker_num, fname, lname, work_experience_company, total_years_experience, salary, age)
    workers_list.append(worker)

def search_by_num(workers_list, worker_num):
    for i in workers_list:
        if i.worker_num == worker_num:
            print(True)
            break
    else:
        print(False)
def search_by_name_experience(workers_list, fname, lname, work_experience_company):
    for i in workers_list:
        if i.fname == fname and i.lname == lname and i.work_experience_company == work_experience_company:
            i.worker_information()
def add_worker(workers_list, worker):
    workers_list.append(worker)
def remove_worker(workers_list, worker_num):
    for i in workers_list:
        if i.worker_num == worker_num:
            workers_list.remove(i)
            print('Information deleted')
            break
    else:
        print('Wrong worker_num')