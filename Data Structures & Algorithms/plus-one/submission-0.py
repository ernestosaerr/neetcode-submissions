class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        

        numero_entero = int("".join(str(x) for x in digits))

        numero_entero += 1

        result =  [int(digito) for digito in str(numero_entero)]

        return result