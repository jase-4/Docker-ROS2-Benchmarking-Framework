// generated from rosidl_generator_c/resource/idl__description.c.em
// with input from clearpath_platform_msgs:msg/Temperature.idl
// generated code does not contain a copyright notice

#include "clearpath_platform_msgs/msg/detail/temperature__functions.h"

ROSIDL_GENERATOR_C_PUBLIC_clearpath_platform_msgs
const rosidl_type_hash_t *
clearpath_platform_msgs__msg__Temperature__get_type_hash(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_type_hash_t hash = {1, {
      0xfe, 0x04, 0xf0, 0xc0, 0x51, 0xd2, 0x1c, 0xde,
      0x61, 0x51, 0x67, 0x75, 0x46, 0x51, 0x7f, 0x23,
      0xfe, 0x84, 0x6b, 0x62, 0x40, 0x6b, 0x45, 0x09,
      0x85, 0x69, 0xba, 0xc5, 0x2d, 0x8e, 0x7b, 0x68,
    }};
  return &hash;
}

#include <assert.h>
#include <string.h>

// Include directives for referenced types
#include "builtin_interfaces/msg/detail/time__functions.h"
#include "std_msgs/msg/detail/header__functions.h"

// Hashes for external referenced types
#ifndef NDEBUG
static const rosidl_type_hash_t builtin_interfaces__msg__Time__EXPECTED_HASH = {1, {
    0xb1, 0x06, 0x23, 0x5e, 0x25, 0xa4, 0xc5, 0xed,
    0x35, 0x09, 0x8a, 0xa0, 0xa6, 0x1a, 0x3e, 0xe9,
    0xc9, 0xb1, 0x8d, 0x19, 0x7f, 0x39, 0x8b, 0x0e,
    0x42, 0x06, 0xce, 0xa9, 0xac, 0xf9, 0xc1, 0x97,
  }};
static const rosidl_type_hash_t std_msgs__msg__Header__EXPECTED_HASH = {1, {
    0xf4, 0x9f, 0xb3, 0xae, 0x2c, 0xf0, 0x70, 0xf7,
    0x93, 0x64, 0x5f, 0xf7, 0x49, 0x68, 0x3a, 0xc6,
    0xb0, 0x62, 0x03, 0xe4, 0x1c, 0x89, 0x1e, 0x17,
    0x70, 0x1b, 0x1c, 0xb5, 0x97, 0xce, 0x6a, 0x01,
  }};
#endif

static char clearpath_platform_msgs__msg__Temperature__TYPE_NAME[] = "clearpath_platform_msgs/msg/Temperature";
static char builtin_interfaces__msg__Time__TYPE_NAME[] = "builtin_interfaces/msg/Time";
static char std_msgs__msg__Header__TYPE_NAME[] = "std_msgs/msg/Header";

// Define type names, field names, and default values
static char clearpath_platform_msgs__msg__Temperature__FIELD_NAME__header[] = "header";
static char clearpath_platform_msgs__msg__Temperature__FIELD_NAME__temperatures[] = "temperatures";

static rosidl_runtime_c__type_description__Field clearpath_platform_msgs__msg__Temperature__FIELDS[] = {
  {
    {clearpath_platform_msgs__msg__Temperature__FIELD_NAME__header, 6, 6},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_NESTED_TYPE,
      0,
      0,
      {std_msgs__msg__Header__TYPE_NAME, 19, 19},
    },
    {NULL, 0, 0},
  },
  {
    {clearpath_platform_msgs__msg__Temperature__FIELD_NAME__temperatures, 12, 12},
    {
      rosidl_runtime_c__type_description__FieldType__FIELD_TYPE_FLOAT_UNBOUNDED_SEQUENCE,
      0,
      0,
      {NULL, 0, 0},
    },
    {NULL, 0, 0},
  },
};

static rosidl_runtime_c__type_description__IndividualTypeDescription clearpath_platform_msgs__msg__Temperature__REFERENCED_TYPE_DESCRIPTIONS[] = {
  {
    {builtin_interfaces__msg__Time__TYPE_NAME, 27, 27},
    {NULL, 0, 0},
  },
  {
    {std_msgs__msg__Header__TYPE_NAME, 19, 19},
    {NULL, 0, 0},
  },
};

const rosidl_runtime_c__type_description__TypeDescription *
clearpath_platform_msgs__msg__Temperature__get_type_description(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static bool constructed = false;
  static const rosidl_runtime_c__type_description__TypeDescription description = {
    {
      {clearpath_platform_msgs__msg__Temperature__TYPE_NAME, 39, 39},
      {clearpath_platform_msgs__msg__Temperature__FIELDS, 2, 2},
    },
    {clearpath_platform_msgs__msg__Temperature__REFERENCED_TYPE_DESCRIPTIONS, 2, 2},
  };
  if (!constructed) {
    assert(0 == memcmp(&builtin_interfaces__msg__Time__EXPECTED_HASH, builtin_interfaces__msg__Time__get_type_hash(NULL), sizeof(rosidl_type_hash_t)));
    description.referenced_type_descriptions.data[0].fields = builtin_interfaces__msg__Time__get_type_description(NULL)->type_description.fields;
    assert(0 == memcmp(&std_msgs__msg__Header__EXPECTED_HASH, std_msgs__msg__Header__get_type_hash(NULL), sizeof(rosidl_type_hash_t)));
    description.referenced_type_descriptions.data[1].fields = std_msgs__msg__Header__get_type_description(NULL)->type_description.fields;
    constructed = true;
  }
  return &description;
}

static char toplevel_type_raw_source[] =
  "# Location of temperature sensors.\n"
  "\n"
  "std_msgs/Header header\n"
  "\n"
  "# Jackal (J100)\n"
  "uint8 J100_MCU=0\n"
  "uint8 J100_PCB=1\n"
  "\n"
  "# Dingo 1.0 (D100)\n"
  "uint8 D100_MCU=0\n"
  "uint8 D100_PCB=1\n"
  "\n"
  "# Dingo 1.5 (D150)\n"
  "uint8 D150_MCU=0\n"
  "uint8 D150_PCB=1\n"
  "\n"
  "# Warthog (W200)\n"
  "uint8 W200_MCU=0\n"
  "\n"
  "# Ridgeback (R100)\n"
  "uint8 R100_MCU=0\n"
  "uint8 R100_PCB=1\n"
  "\n"
  "# Common Core (CC01)\n"
  "uint8 CC01_MCU=0\n"
  "uint8 CC01_FAN1=1\n"
  "uint8 CC01_FAN2=2\n"
  "uint8 CC01_FAN3=3\n"
  "uint8 CC01_FAN4=4\n"
  "uint8 CC01_FAN5=5\n"
  "uint8 CC01_FAN6=6\n"
  "uint8 CC01_FAN7=7\n"
  "uint8 CC01_FAN8=8\n"
  "uint8 CC01_5V_INDUCTOR=9\n"
  "uint8 CC01_MAIN_GND_LUG=10\n"
  "uint8 CC01_24V_DCDC=11\n"
  "uint8 CC01_12V_DCDC=12\n"
  "uint8 CC01_EXT_1=13\n"
  "uint8 CC01_EXT_2=14\n"
  "uint8 CC01_EXT_3=15\n"
  "uint8 CC01_EXT_4=16\n"
  "uint8 CC01_BREAKOUT_1=17\n"
  "uint8 CC01_BREAKOUT_2=18\n"
  "\n"
  "# Array of temperature readings in Celsius\n"
  "float32[] temperatures";

static char msg_encoding[] = "msg";

// Define all individual source functions

const rosidl_runtime_c__type_description__TypeSource *
clearpath_platform_msgs__msg__Temperature__get_individual_type_description_source(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static const rosidl_runtime_c__type_description__TypeSource source = {
    {clearpath_platform_msgs__msg__Temperature__TYPE_NAME, 39, 39},
    {msg_encoding, 3, 3},
    {toplevel_type_raw_source, 785, 785},
  };
  return &source;
}

const rosidl_runtime_c__type_description__TypeSource__Sequence *
clearpath_platform_msgs__msg__Temperature__get_type_description_sources(
  const rosidl_message_type_support_t * type_support)
{
  (void)type_support;
  static rosidl_runtime_c__type_description__TypeSource sources[3];
  static const rosidl_runtime_c__type_description__TypeSource__Sequence source_sequence = {sources, 3, 3};
  static bool constructed = false;
  if (!constructed) {
    sources[0] = *clearpath_platform_msgs__msg__Temperature__get_individual_type_description_source(NULL),
    sources[1] = *builtin_interfaces__msg__Time__get_individual_type_description_source(NULL);
    sources[2] = *std_msgs__msg__Header__get_individual_type_description_source(NULL);
    constructed = true;
  }
  return &source_sequence;
}
