class Solution:
    def canPlaceFlowers(self, flowerbed: List[int], n: int) -> bool:
        
        prev = 0
        for i in range(len(flowerbed)-1):
            if prev == 0 and flowerbed[i] == 0 and flowerbed[i+1] == 0:
                flowerbed[i] = 1
                if n == 0:
                    return True
                n -= 1
            prev = flowerbed[i]
            
        if prev == 0 and flowerbed[-1] == 0:
            n -= 1
        return True if n <= 0 else False