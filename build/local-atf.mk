# The raw TF-A source is shared. Keep OpenWrt stamps and TF-A objects per variant.
USE_SOURCE_DIR := $(TOPDIR)/../bl-mt798x-dhcpd/atf-20260123
PKG_BUILD_DIR = $(BUILD_DIR)/$(PKG_NAME)-$(BUILD_VARIANT)/local-$(PKG_VERSION)
include $(INCLUDE_DIR)/package.mk

define Build/Prepare
	rsync -a --exclude='/build' --exclude='/.*' "$(USE_SOURCE_DIR)/" "$(PKG_BUILD_DIR)/"
endef
