include $(TOPDIR)/rules.mk

PKG_NAME:=vlmcsd
PKG_VERSION:=1113.0.0
PKG_RELEASE:=1

PKG_SOURCE_PROTO:=git
PKG_SOURCE_URL:=https://github.com/Wind4/vlmcsd.git
PKG_SOURCE_VERSION:=70e03572b254688b8c3557f898e7ebd765d29ae1
PKG_SOURCE:=$(PKG_NAME)-$(PKG_VERSION).tar.zst
PKG_MIRROR_HASH:=964b130e591e26526836896be2ab34165fa4885a2ac863e91c2d66d35b6c8f7a
PKG_BUILD_DIR:=$(BUILD_DIR)/$(PKG_NAME)-$(PKG_VERSION)
PKG_LICENSE:=MIT

include $(INCLUDE_DIR)/package.mk

define Package/vlmcsd
  SECTION:=net
  CATEGORY:=Network
  TITLE:=KMS server emulator (vlmcsd)
  URL:=https://github.com/Wind4/vlmcsd
endef

define Package/vlmcsd/description
 vlmcsd is a replacement for Microsoft's KMS server.
endef

define Package/vlmcsd/conffiles
/etc/vlmcsd/vlmcsd.ini
endef

define Build/Compile
	$(MAKE) -j1 -C $(PKG_BUILD_DIR) \
		COMPILER_LANGUAGE=c \
		CC="$(TARGET_CROSS)gcc" \
		CFLAGS="-Os -std=gnu99" \
		PLATFORM=Linux
endef

define Package/vlmcsd/install
	$(INSTALL_DIR) $(1)/usr/bin
	$(INSTALL_BIN) $(PKG_BUILD_DIR)/bin/vlmcsd $(1)/usr/bin/vlmcsd
	$(INSTALL_DIR) $(1)/etc/vlmcsd
	$(INSTALL_CONF) $(PKG_BUILD_DIR)/etc/vlmcsd.ini $(1)/etc/vlmcsd/vlmcsd.ini
	$(INSTALL_DIR) $(1)/etc/init.d
	$(INSTALL_BIN) ./files/vlmcsd.init $(1)/etc/init.d/vlmcsd
endef

$(eval $(call BuildPackage,vlmcsd))
