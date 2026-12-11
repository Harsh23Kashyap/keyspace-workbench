// Original application audit driver; links the separately acquired, pinned upstream.
#include <iostream>
#include <string>
#include <vector>
#include <cstdint>
#include "config.h"
#include "compiler.hh"
#include "masstree.hh"
#include "kvthread.hh"
#include "masstree_tcursor.hh"
#include "masstree_insert.hh"
#include "masstree_get.hh"
#include "masstree_remove.hh"
#include "masstree_scan.hh"
relaxed_atomic<mrcu_epoch_type> active_epoch(1), globalepoch(1);
volatile bool recovering=false;
struct Params:Masstree::nodeparams<15,15>{typedef uint64_t value_type;typedef Masstree::value_print<value_type> value_print_type;typedef threadinfo threadinfo_type;};
using Table=Masstree::basic_table<Params>;
std::string decode(const std::string& s){always_assert(s.size()%2==0);std::string out;for(size_t i=0;i<s.size();i+=2)out.push_back(char(std::stoul(s.substr(i,2),nullptr,16)));return out;}
void print_ids(const std::vector<uint64_t>& ids){std::cout<<'[';for(size_t i=0;i<ids.size();++i){if(i)std::cout<<',';std::cout<<ids[i];}std::cout<<']';}
struct Collector{
 const std::vector<std::string>& keys;std::string prefix;std::vector<uint64_t> ids;
 template<class S,class K>void visit_leaf(const S&,const K&,threadinfo&){}
 template<class K>bool visit_value(const K&,uint64_t value,threadinfo&){always_assert(value<keys.size());if(keys[value].compare(0,prefix.size(),prefix)!=0)return false;ids.push_back(value);return true;}
};
int main(){
 size_t n,q;std::cin>>n>>q;always_assert(n>0&&q>0);std::vector<std::string> keys;std::string hex;
 for(size_t i=0;i<n;++i){std::cin>>hex;keys.push_back(decode(hex));}
 std::vector<std::string> prefixes;for(size_t i=0;i<q;++i){std::cin>>hex;prefixes.push_back(decode(hex));}always_assert(bool(std::cin));
 threadinfo* ti=threadinfo::make(threadinfo::TI_MAIN,-1);Table tree;tree.initialize(*ti);size_t overwritten=0;
 for(size_t i=0;i<n;++i){Masstree::tcursor<Params> cursor(tree,Masstree::Str(keys[i].data(),keys[i].size()));bool found=cursor.find_insert(*ti);overwritten+=found;cursor.value()=i;fence();cursor.finish(found?0:1,*ti);}
 std::cout<<"{\"inserted\":"<<n<<",\"overwrites\":"<<overwritten<<",\"gets\":[";
 for(size_t i=0;i<n;++i){uint64_t value=0;bool found=tree.get(Masstree::Str(keys[i].data(),keys[i].size()),value,*ti);if(i)std::cout<<',';if(found)std::cout<<value;else std::cout<<"null";}
 Collector all{keys,"",{}};tree.scan(Masstree::Str("",0),true,all,*ti);std::cout<<"],\"scan\":";print_ids(all.ids);std::cout<<",\"queries\":[";
 for(size_t i=0;i<q;++i){Collector c{keys,prefixes[i],{}};tree.scan(Masstree::Str(prefixes[i].data(),prefixes[i].size()),true,c,*ti);if(i)std::cout<<',';print_ids(c.ids);}
 std::cout<<"]}\n";
}
