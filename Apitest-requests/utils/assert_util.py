from utils.logger import logger

class AssertUtil:
    @staticmethod
    def assert_status_code(response, expected_code):
        """
        断言状态码
        """
        actual_code = response.status_code
        assert actual_code == expected_code, \
            f"状态码断言失败, 预期: {expected_code}, 实际: {actual_code}"
        logger.info(f"状态码断言成功: {actual_code} == {expected_code}")
    
    @staticmethod
    def assert_json_key(response, key):
        """
        断言JSON响应包含指定key
        """
        json_data = response.json()
        assert key in json_data, f"JSON key断言失败, 未找到key: {key}" 
        logger.info(f"JSON key断言成功: {key} 存在")
        return json_data[key]
    
    @staticmethod
    def assert_json_value(response, key, expected_value):
        """
        断言JSON响应中指定key的值
        """
        actual_value = AssertUtil.assert_json_key(response, key)
        assert actual_value == expected_value, \
            f"JSON值断言失败, key: {key}, 预期: {expected_value}, 实际: {actual_value}"
        logger.info(f"JSON值断言成功: {key} == {expected_value}")
    
    @staticmethod
    def assert_response_time(response, max_time):
        """
        断言响应时间
        """
        actual_time = response.elapsed.total_seconds()
        assert actual_time <= max_time, \
            f"响应时间断言失败, 最大允许: {max_time}s, 实际: {actual_time}s"
        logger.info(f"响应时间断言成功: {actual_time}s <= {max_time}s")