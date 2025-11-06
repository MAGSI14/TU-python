class Worker:
    def __init__(self, worker_num, fname, lname, work_experience_company, total_years_experience, salary, age):
        self.worker_num = worker_num
        self.fname = fname
        self.lname = lname
        self.work_experience_company = work_experience_company
        self.total_years_sxperience = total_years_experience
        self.salary = salary
        self.age = age
    def worker_information(self):
        return '{self.worker_num}, {self.fname} {self.lname}, {self.work_experience_company}, {self.total_years_sxperience}, {self.salary}, {self.age}'
    def salary_bonus(self):
        if self.work_experience_company >=5 and self.work_experience_company<=10:
            self.salary = self.salary*1.015
        elif self.work_experience_company > 10:
            self.salary = self.salary*1.02
        elif self.total_years_sxperience < 5:
            self.salary = self.salary*1.005

workers_list = []
for i in range(5):
    worker_num = input('enter worker num: ')
    fname = input('enter first name: ')
    lname = input('enter last name: ')
    work_experience_company = int(input('enter years of experience in the company: '))
    total_years_experience = int(input('enter years of experience in total: '))
    salary = float(input('enter salary: '))
    age = int(input('enter age: '))
    worker = Worker(worker_num, fname, lname, work_experience_company, total_years_experience, salary, age)
    workers_list.append(worker)

def search_by_num(workers_list, snumber):
    for worker in workers_list:
        if worker.worker_num == snumber:
            return True
    else:
        return False
    
def search_by_name_experience(workers_list, name, experience):
    found_serchr = [worker for worker in workers_list if worker.fname == name and worker.work_experience_company == experience]
    return found_serchr

    