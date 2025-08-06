list(APPEND sources
  CDJK.cc
  CompositeJK.cc
  COSK.cc
  DirectDFJ.cc
  DirectJK.cc
  DiskDFJK.cc
  DiskJK.cc
  GTFockJK.cc
  LinK.cc
  MemDFJK.cc
  PKJK.cc
  PK_workers.cc
  PKmanagers.cc
  SplitJK.cc
  apps.cc
  cubature.cc
  hamiltonian.cc
  jk.cc
  points.cc
  sap.cc
  snLinK.cc
  solver.cc
  soscf.cc
  v.cc
  wrapper.cc
  )

psi4_add_module(lib fock sources)

target_compile_definitions(fock
  PRIVATE
    "restrict=${RESTRICT_KEYWORD}"
    $<$<BOOL:${ENABLE_GTFOCK}>:ENABLE_GTFOCK>
<<<<<<< HEAD
<<<<<<< HEAD
    psi4_SHGSHELL_ORDERING=${psi4_SHGSHELL_ORDERING}
=======
    LIBINT2_SHGAUSS_ORDERING=${LIBINT2_SHGAUSS_ORDERING}
>>>>>>> b6949cf71 (solid harmonics use runtime switchable L2 and compile-time switchable psi4)
=======
    psi4_SHGSHELL_ORDERING=${psi4_SHGSHELL_ORDERING}
>>>>>>> b19e8ced7 (next steps for Linux)
  )

target_link_libraries(fock
  PRIVATE
    gau2grid::gg
    pybind11::headers
    Libint2::cxx  # for <libint2/config.h>
  )

if(TARGET gauxc::gauxc)
  target_compile_definitions(fock
    PUBLIC
      USING_gauxc
    )
  target_link_libraries(fock
    PUBLIC 
      gauxc::gauxc 
    )
endif()

if(TARGET IntegratorXX::IntegratorXX)
  target_link_libraries(fock
    PRIVATE
      IntegratorXX::IntegratorXX
    )
endif()

if(TARGET BrianQC::static_wrapper)
  target_compile_definitions(fock
    PUBLIC
      USING_BrianQC
    )
  target_include_directories(fock
    PUBLIC
      $<TARGET_PROPERTY:BrianQC::static_wrapper,INTERFACE_INCLUDE_DIRECTORIES>
    )
endif()
