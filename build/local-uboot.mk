# Each variant needs its own build dir: .config lives in the source tree, so a
# shared USE_SOURCE_DIR lets the last variant compiled overwrite the others.
USE_SOURCE_DIR:=$(TOPDIR)/../bl-mt798x-dhcpd/uboot-mtk-20250711
PKG_BUILD_DIR:=$(BUILD_DIR)/$(PKG_NAME)-$(BUILD_VARIANT)/u-boot-$(PKG_VERSION)
include $(INCLUDE_DIR)/package.mk

# Override the USE_SOURCE_DIR symlink: copy the tree so each variant keeps its
# own .config, include/config and include/generated.
define Build/Prepare
	rsync -a --exclude='/.git' --exclude='/build' --exclude='/.config' \
		--exclude='/include/config' --exclude='/include/generated' \
		"$(USE_SOURCE_DIR)/" "$(PKG_BUILD_DIR)/"
endef
