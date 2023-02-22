from addons import *

<<<<<<< HEAD
@ctest_labeler("quick;scf;freq;cart;findif;d2ints")
=======
@ctest_labeler("quick;scf;freq;cart;d2ints")
>>>>>>> c153ffaf6 (allow d2-less eri to pass tests)
def test_scf_hess5():
    ctest_runner(__file__)

