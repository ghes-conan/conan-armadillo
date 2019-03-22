from conans import ConanFile, CMake, tools
import os
import shutil


class ArmadilloConan(ConanFile):
    name = "armadillo"
    version = "9.300.2"
    license = "Apache License 2.0"
    author = "Yang Yang (yang@vaticlabs.com)"
    url = "https://github.vaticlabs.net/conan/conan-armadillo"
    description = "C++ library for linear algebra & scientific computing"
    settings = "os", "build_type"
    options = {
        "use_extern_cxx11_rng": [True, False],
        "use_system_mkl": [True, False],
        "link_with_mkl": [True, False],
    }
    default_options = "use_system_mkl=False", "link_with_mkl=True", "use_extern_cxx11_rng=False"
    generators = "cmake"
    source_folder_name = "armadillo-{0}".format(version)
    source_tar_file = "{0}.tar.xz".format(source_folder_name)

    def requirements(self):
        # self.requires("openblas/0.3.5@conan/stable")
        if not self.options.use_system_mkl and self.options.link_with_mkl:
            self.requires("intel_mkl/2019.2@vatic/testing")

    def source(self):
        tools.download(
            "http://sourceforge.net/projects/arma/files/{0}".format(
                self.source_tar_file),
            self.source_tar_file)
        self.run("tar -xvf {0}".format(self.source_tar_file))
        os.rename(self.source_folder_name, "sources")

    def configure(self):
        if self.options.use_system_mkl and not self.options.link_with_mkl:
            raise Exception("use_system_mkl option only allowed when link_with_mkl is also True")

    def package(self):
        self.copy("*", dst="include", src="sources/include")

    def package_info(self):
        if self.options.use_extern_cxx11_rng:
            self.cpp_info.defines.append("ARMA_USE_EXTERN_CXX11_RNG")

        if self.settings.build_type == "Release":
            self.cpp_info.defines.append("ARMA_NO_DEBUG")

    def package_id(self):
        self.info.header_only()
