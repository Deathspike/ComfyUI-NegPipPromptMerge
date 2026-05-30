from time import time

from .pipeline import Pipeline

begin = time()
positive = "1girl, celica"
negative = "(smile)"
Pipeline.DEFAULT.run(positive, negative)
print(f"finished in {time() - begin:.2g}s")
