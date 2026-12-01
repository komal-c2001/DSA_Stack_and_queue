class Patient:
    def __init__(self,pid,name,priority):
        self.pid = pid
        self.name = name
        self.priority = priority
class Hospital:
    def __init__(self):
        self.queue = []

    def enqueue(self,pid,name,priority):
        if priority not in [1,2,3]:
            print("Invalid Priority")
            return
        P = Patient(pid,name,priority)
        self.queue.append(P)
        self.queue.sort(key = lambda x : x.priority)
        print("Patient added successfully")

    def display_next(self):
        if len(self.queue) == 0:
            print("No patient waiting")
        else:
             p = self.queue[0]
             print("\nNext Patient")
             print("Pid :" , p.pid)
             print("Name : ",p.name)
             print("Priority : ",p.priority)

    def display_all(self):
        if len(self.queue) == 0:
            print("No waiting patient")
        else:
            print("Waiting patients")
            for p in self.queue:
                print("ID : ",p.pid)
                print("Name : ",p.name)
                print("Priority : ",p.priority)
                
    def dequeue(self):
        if len(self.queue) == 0:
            print("No patient to treat")
        else:
            p = self.queue.pop(0)
            print("Patient Name : ",p.name)

    def search_patient(self,pid):
        if len(self.queue) == 0:
            print("No patient waiting")
        else:
            for p in self.queue:
                if p.pid == pid:
                    print("ID : ",p.pid)
                    print("Name : ",p.name)
                    print("Priority : ",p.priority) 
                    return
            print("Patient not found")

    def update_priority(self,pid,priority):
            if priority not in [1,2,3]:
                print("Invalid Priority")
                return
            for p in self.queue:
                if p.pid == pid:
                    p.priority = priority
                    self.queue.sort(key = lambda x : x.priority)
                    print("Patient updated successfully")
                    return
            print("Patient not found")

    def remove_patient(self, pid):
        for p in self.queue:
            if p.pid == pid:
                self.queue.remove(p)
                print("Patient Removed Successfully!")
                return
        print("Patient Not Found!")

    def count_patients(self):
        print("Total waiting patients : ",len(self.queue))

h = Hospital()
while True:

    print("\n--- Hospital Emergency Management ---")
    print("1. Add Patient")
    print("2. Display Next Patient")
    print("3. Remove Next Patient")
    print("4. Display All Patients")
    print("5. Search Patient")
    print("6. Update Priority")
    print("7. Remove Specific Patient")
    print("8. Count Patients")
    print("9. Exit")

    ch = int(input("Enter your choice: "))

    if ch == 1:

        pid = int(input("Enter Patient ID: "))
        name = input("Enter Patient Name: ")
        priority = int(input("Enter Priority (1-Critical, 2-Serious, 3-Normal): "))

        h.enqueue(pid, name, priority)

    elif ch == 2:
        h.display_next()

    elif ch == 3:
        h.dequeue()

    elif ch == 4:
        h.display_all()

    elif ch == 5:
        pid = int(input("Enter Patient ID to Search: "))
        h.search_patient(pid)

    elif ch == 6:
        pid = int(input("Enter Patient ID: "))
        priority = int(input("Enter New Priority: "))
        h.update_priority(pid, priority)

    elif ch == 7:
        pid = int(input("Enter Patient ID to Remove: "))
        h.remove_patient(pid)

    elif ch == 8:
        h.count_patients()

    elif ch == 9:
        print("Thank you!")
        break

    else:
        print("Invalid Choice!")
