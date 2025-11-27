"""
如何使用 openreview 请求 profiles/search 的示例

这个文件展示了使用 openreview 库的 search_profiles 方法的各种方式。
"""

import openreview

# 初始化客户端
# 如果需要认证，可以传入 baseurl 和 token
client = openreview.Client(
    baseurl='https://openreview.net',  # 或者使用其他 OpenReview 实例
    # token='your_token_here'  # 可选：如果需要认证
)

# ============================================
# 方法 1: 通过 ID 搜索（POST 请求）
# ============================================
print("=== 通过 ID 搜索 ===")
profiles_by_id = client.search_profiles(ids=['~John_Doe1', '~Jane_Smith1'])
# 返回: list[Profile]
for profile in profiles_by_id:
    print(f"Profile ID: {profile.id}, Name: {profile.content.get('names', [{}])[0].get('fullname', 'N/A')}")

# ============================================
# 方法 2: 通过邮箱搜索（POST 请求）
# ============================================
print("\n=== 通过邮箱搜索 ===")
profiles_by_email = client.search_profiles(emails=['user@example.com', 'another@example.com'])
# 返回: dict{email: list[Profile]}
# 注意：一个邮箱可能对应多个 profile
for email, profiles in profiles_by_email.items():
    print(f"Email: {email}, 找到 {len(profiles)} 个 profile(s)")
    for profile in profiles:
        print(f"  - Profile ID: {profile.id}")

# ============================================
# 方法 3: 通过已确认邮箱搜索（POST 请求）
# ============================================
print("\n=== 通过已确认邮箱搜索 ===")
profiles_by_confirmed_email = client.search_profiles(confirmedEmails=['confirmed@example.com'])
# 返回: dict{email: Profile}
# 注意：每个已确认邮箱只返回一个 profile
for email, profile in profiles_by_confirmed_email.items():
    print(f"Email: {email}, Profile ID: {profile.id}")

# ============================================
# 方法 4: 通过搜索词搜索（GET 请求）
# ============================================
print("\n=== 通过搜索词搜索 ===")
profiles_by_term = client.search_profiles(term='John', use_ES=True)
# 返回: list[Profile]
# term 会在用户名或邮箱中搜索子字符串
# use_ES=True 使用 Elasticsearch（更快更准确）
print(f"找到 {len(profiles_by_term)} 个匹配的 profile(s)")

# ============================================
# 方法 5: 通过全名搜索（GET 请求）
# ============================================
print("\n=== 通过全名搜索 ===")
profiles_by_fullname = client.search_profiles(fullname='John Doe', use_ES=True)
# 返回: list[Profile]
for profile in profiles_by_fullname:
    print(f"Profile ID: {profile.id}")

# ============================================
# 方法 6: 通过姓名组成部分搜索（GET 请求）
# ============================================
print("\n=== 通过姓名组成部分搜索 ===")
profiles_by_name = client.search_profiles(
    first='John',
    middle='Middle',  # 可选
    last='Doe',
    use_ES=True
)
# 返回: list[Profile]
for profile in profiles_by_name:
    print(f"Profile ID: {profile.id}")

# ============================================
# 方法 7: 通过关系搜索（GET 请求）
# ============================================
print("\n=== 通过关系搜索 ===")
profiles_by_relation = client.search_profiles(relation='~Some_User1')
# 返回: list[Profile]
# 搜索与指定用户相关的 profile
for profile in profiles_by_relation:
    print(f"Profile ID: {profile.id}")

# ============================================
# 方法 8: 通过组（Group）搜索（GET 请求）
# ============================================
print("\n=== 通过组搜索 ===")
# 搜索指定组中的所有 profiles
# 例如：搜索 ICLR 2026 会议中某个 submission 的 reviewer 组
group_id = 'ICLR.cc/2026/Conference/Submission153/Reviewer_uwv1'
profiles_by_group = client.search_profiles(group=group_id)
# 返回: list[Profile]
# 返回该组中的所有成员 profiles
print(f"组 {group_id} 中有 {len(profiles_by_group)} 个成员")
for profile in profiles_by_group:
    print(f"Profile ID: {profile.id}")

# ============================================
# 实际使用示例
# ============================================

# 示例 1: 查找特定用户的 profile
def find_user_by_email(email):
    """通过邮箱查找用户 profile"""
    profiles = client.search_profiles(confirmedEmails=[email])
    if email in profiles:
        return profiles[email]
    return None

# 示例 2: 批量查找多个用户的 profiles
def find_users_by_ids(user_ids):
    """通过 ID 列表批量查找用户 profiles"""
    profiles = client.search_profiles(ids=user_ids)
    return {profile.id: profile for profile in profiles}

# 示例 3: 搜索用户（模糊搜索）
def search_users_by_name(name):
    """通过姓名搜索用户"""
    profiles = client.search_profiles(fullname=name, use_ES=True)
    return profiles

# 示例 4: 获取组中的所有成员 profiles
def get_group_profiles(group_id):
    """通过组 ID 获取该组中的所有成员 profiles"""
    profiles = client.search_profiles(group=group_id)
    return profiles

# 使用示例
if __name__ == '__main__':
    # 注意：这些示例需要有效的 OpenReview 账户和数据
    # 在实际使用时，请替换为真实的邮箱、ID 或姓名
    
    # 示例：查找单个用户
    # profile = find_user_by_email('user@example.com')
    # if profile:
    #     print(f"找到用户: {profile.id}")
    
    # 示例：批量查找
    # user_ids = ['~User1', '~User2']
    # profiles_dict = find_users_by_ids(user_ids)
    # print(f"找到 {len(profiles_dict)} 个用户")
    
    # 示例：获取组中的 profiles
    # group_id = 'ICLR.cc/2026/Conference/Submission153/Reviewer_uwv1'
    # profiles = get_group_profiles(group_id)
    # print(f"组中有 {len(profiles)} 个成员")
    
    pass
