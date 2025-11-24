from abc import ABC, abstractmethod
class A(ABC):
    @abstractmethod
    def add(self,a,b):
        pass

    @abstractmethod
    def sub(self,a,b):
        pass

    @abstractmethod
    def mul(self,a,b):
        pass

    @abstractmethod
    def div(self,a,b):
        pass
class B(A):
    def add(self,a,b):
        return a+b
    def sub(self,a,b):
        return a-b
    def mul(self,a,b):
        return a*b
    def div(self,a,b):
        return a/b
class C:
    def use_B(self, calc: A):
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        print("\n--- Results ---")
        print("Addition:", calc.add(a, b))
        print("Subtraction:", calc.sub(a, b))
        print("Multiplication:", calc.mul(a, b))
        print("Division:", calc.div(a, b))


client = C()
client.use_B(B())


    
